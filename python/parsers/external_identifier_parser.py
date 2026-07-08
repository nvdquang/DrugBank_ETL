"""
external_identifier_parser.py

Parse Drug External Identifiers from DrugBank XML.

Output:
    drug_external_identifiers.csv

Columns:
    drug_id
    resource
    identifier

Author : Nguyen Vu Duy Quang
Version : 1.1
"""

from __future__ import annotations

from typing import List

from lxml import etree

from python.models import ExternalIdentifier
from python.parsers.basic_parser import BasicParser


class ExternalIdentifierParser(BasicParser):
    """
    Parse external identifiers of one drug.
    """

    def parse(
        self,
        drug: etree._Element
    ) -> List[ExternalIdentifier]:

        results: List[ExternalIdentifier] = []

        drug_id = self.get_drugbank_id(drug)

        identifier_nodes = self.find_all(
            drug,
            "db:external-identifiers/db:external-identifier"
        )

        for node in identifier_nodes:

            resource = self.get_text(
                node,
                "db:resource"
            )

            identifier = self.get_text(
                node,
                "db:identifier"
            )

            if not resource or not identifier:
                continue

            results.append(

                ExternalIdentifier(

                    drug_id=drug_id,

                    resource=resource,

                    identifier=identifier

                )

            )

        return self.unique_by(
            results,
            lambda x: (
                x.drug_id,
                x.resource,
                x.identifier
            )
        )

    def to_csv_rows(
        self,
        drug: etree._Element
    ) -> List[List]:
        """
        Convert parsed external identifiers to CSV rows.

        CSV Format

        drug_id,
        resource,
        identifier
        """

        rows: List[List] = []

        for item in self.parse(drug):

            rows.append(

                [

                    item.drug_id,

                    item.resource,

                    item.identifier

                ]

            )

        return rows