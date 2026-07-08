"""
partner_parser.py

Parse Drug Targets / Enzymes / Transporters / Carriers
into Partner objects.

Output:
    partners_raw.csv

Columns:
    partner_id
    name
    organism
    uniprot_id

Author : Nguyen Vu Duy Quang
Version : 2.1
"""

from __future__ import annotations

from typing import Dict, List

from lxml import etree

from python.logger import logger
from python.models import Partner
from python.parsers.basic_parser import BasicParser


class PartnerParser(BasicParser):
    """
    Parse all biological partners.

    Sources
    -------
    - targets
    - enzymes
    - transporters
    - carriers

    Duplicate partner_id values are exported only once.
    If the same partner_id appears with different metadata,
    a warning is written to the log.
    """

    PARTNER_TYPES = (
        "targets",
        "enzymes",
        "transporters",
        "carriers",
    )

    def __init__(self):

        super().__init__()

        #
        # partner_id -> Partner
        #
        self._partners: Dict[str, Partner] = {}

    # ------------------------------------------------------
    # Parse all partners of one drug
    # ------------------------------------------------------

    def parse(
        self,
        drug: etree._Element
    ) -> List[Partner]:

        results: List[Partner] = []

        for section in self.PARTNER_TYPES:

            xpath = f"db:{section}/db:{section[:-1]}"

            for node in self.find_all(drug, xpath):

                partner = self.parse_partner(node)

                if partner is None:
                    continue

                old = self._partners.get(partner.partner_id)

                #
                # First occurrence
                #
                if old is None:

                    self._partners[partner.partner_id] = partner
                    results.append(partner)
                    continue

                #
                # Same partner_id but different metadata
                #
                if (
                    old.name != partner.name
                    or old.organism != partner.organism
                    or old.uniprot_id != partner.uniprot_id
                ):

                    logger.warning(

                        "Partner %s has inconsistent metadata.\n"
                        "Existing: (%s, %s, %s)\n"
                        "Current : (%s, %s, %s)",

                        partner.partner_id,

                        old.name,
                        old.organism,
                        old.uniprot_id,

                        partner.name,
                        partner.organism,
                        partner.uniprot_id,
                    )

        return results

    # ------------------------------------------------------
    # Parse one partner
    # ------------------------------------------------------

    def parse_partner(
        self,
        node: etree._Element
    ) -> Partner | None:

        partner_id = self.get_text(node,"db:id")

        if partner_id == "":
            return None

        name = self.get_text(node, "db:name")

        organism = self.get_text(node, "db:organism")

        uniprot_id = ""

        polypeptide = self.find(node, "db:polypeptide")

        if polypeptide is not None:
            uniprot_id = self.get_attribute(
                polypeptide,
                "id"
            )

        return Partner(
            partner_id=partner_id,
            name=name,
            organism=organism,
            uniprot_id=uniprot_id,
        )

    # ------------------------------------------------------
    # CSV
    # ------------------------------------------------------

    def to_csv_rows(
        self,
        drug: etree._Element
    ) -> List[List]:

        return [
            [
                partner.partner_id,
                partner.name,
                partner.organism,
                partner.uniprot_id,
            ]
            for partner in self.parse(drug)
        ]