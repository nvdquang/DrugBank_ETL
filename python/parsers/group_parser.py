"""
group_parser.py

Parse Drug Groups from DrugBank XML.

Output:
    drug_groups.csv

Columns:
    drug_id
    group_name

Author : Nguyen Vu Duy Quang
Version : 1.1
"""

from __future__ import annotations

from typing import List

from lxml import etree

from python.models import DrugGroup
from python.parsers.basic_parser import BasicParser


class GroupParser(BasicParser):
    """
    Parse <groups> section.

    Example XML

    <groups>
        <group>approved</group>
        <group>investigational</group>
    </groups>
    """

    def parse(
        self,
        drug: etree._Element
    ) -> List[DrugGroup]:
        """
        Parse all groups of one drug.

        Parameters
        ----------
        drug : etree._Element

        Returns
        -------
        List[DrugGroup]
        """

        results: List[DrugGroup] = []

        drug_id = self.get_drugbank_id(drug)

        groups = self.find_all(
            drug,
            "db:groups/db:group"
        )

        for group in groups:

            group_name = self.get_text(
                group,
                "."
            )

            if not group_name:
                continue

            results.append(

                DrugGroup(

                    drug_id=drug_id,

                    group_name=group_name

                )

            )

        return self.unique_by(
            results,
            lambda x: (
                x.drug_id,
                x.group_name
            )
        )

    def to_csv_rows(
        self,
        drug: etree._Element
    ) -> List[List]:
        """
        Convert parsed groups to CSV rows.

        CSV Format

        drug_id,group_name
        """

        rows = []

        for item in self.parse(drug):

            rows.append(

                [

                    item.drug_id,

                    item.group_name

                ]

            )

        return rows