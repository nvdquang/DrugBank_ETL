"""
interaction_parser.py

Parse Drug Interactions and Drug-Partner Interactions
from DrugBank XML.

Outputs:
    drug_interactions.csv
    drug_partner_interactions.csv

Author : Nguyen Vu Duy Quang
Version : 1.1
"""

from __future__ import annotations

from typing import List, Tuple

from lxml import etree

from python.models import (
    DrugInteraction,
    DrugPartnerInteraction,
)

from python.parsers.basic_parser import BasicParser


class InteractionParser(BasicParser):
    """
    Parse

        Drug -> Drug

        Drug -> Target

        Drug -> Enzyme

        Drug -> Transporter

        Drug -> Carrier
    """

    PARTNER_TYPES = {

        "targets": "target",

        "enzymes": "enzyme",

        "transporters": "transporter",

        "carriers": "carrier"

    }

    # ==========================================================
    # Drug - Drug
    # ==========================================================

    def parse_drug_interactions(
        self,
        drug: etree._Element
    ) -> List[DrugInteraction]:

        results: List[DrugInteraction] = []

        drug_id = self.get_drugbank_id(drug)

        nodes = self.find_all(

            drug,

            "db:drug-interactions/db:drug-interaction"

        )

        for node in nodes:

            interact_drug_id = self.get_text(

                node,

                "db:drugbank-id"

            )

            description = self.get_text(

                node,

                "db:description"

            )

            if not interact_drug_id:
                continue

            results.append(

                DrugInteraction(

                    drug_id=drug_id,

                    interact_drug_id=interact_drug_id,

                    description=description

                )

            )

        return self.unique_by(

            results,

            lambda x: (

                x.drug_id,

                x.interact_drug_id,

                x.description

            )

        )

    # ==========================================================
    # Drug - Partner
    # ==========================================================

    def parse_partner_interactions(
        self,
        drug: etree._Element
    ) -> List[DrugPartnerInteraction]:

        results: List[DrugPartnerInteraction] = []

        drug_id = self.get_drugbank_id(drug)

        for section, interaction_type in self.PARTNER_TYPES.items():

            xpath = f"db:{section}/db:{section[:-1]}"

            nodes = self.find_all(

                drug,

                xpath

            )

            for node in nodes:

                partner_id = self.get_text(node, "db:id")

                if partner_id == "":
                    continue

                known_action = self.get_text(

                    node,

                    "db:known-action"

                )

                actions = self.find_all(

                    node,

                    "db:actions/db:action"

                )

                if not actions:

                    results.append(

                        DrugPartnerInteraction(

                            drug_id=drug_id,

                            partner_id=partner_id,

                            interaction_type=interaction_type,

                            known_action=known_action,

                            action=""

                        )

                    )

                    continue

                for action_node in actions:

                    action = self.get_text(

                        action_node,

                        "."

                    )

                    results.append(

                        DrugPartnerInteraction(

                            drug_id=drug_id,

                            partner_id=partner_id,

                            interaction_type=interaction_type,

                            known_action=known_action,

                            action=action

                        )

                    )

        return self.unique_by(

            results,

            lambda x: (

                x.drug_id,

                x.partner_id,

                x.interaction_type,

                x.known_action,

                x.action

            )

        )

    # ==========================================================
    # CSV
    # ==========================================================

    def drug_interaction_rows(
        self,
        drug: etree._Element
    ) -> List[List]:

        rows = []

        for item in self.parse_drug_interactions(drug):

            rows.append(

                [

                    item.drug_id,

                    item.interact_drug_id,

                    item.description

                ]

            )

        return rows

    def partner_interaction_rows(
        self,
        drug: etree._Element
    ) -> List[List]:

        rows = []

        for item in self.parse_partner_interactions(drug):

            rows.append(

                [

                    item.drug_id,

                    item.partner_id,

                    item.interaction_type,

                    item.known_action,

                    item.action

                ]

            )

        return rows

    # ==========================================================
    # Export both
    # ==========================================================

    def to_csv_rows(
        self,
        drug: etree._Element
    ) -> Tuple[List[List], List[List]]:

        return (

            self.drug_interaction_rows(drug),

            self.partner_interaction_rows(drug)

        )