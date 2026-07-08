"""
category_parser.py

Parse Drug Categories from DrugBank XML.

Output:
    drug_categories.csv

Columns:
    drug_id
    category
    mesh_id

Author : Nguyen Vu Duy Quang
Version : 1.1
"""

from __future__ import annotations

from typing import List

from lxml import etree

from python.models import DrugCategory
from python.parsers.basic_parser import BasicParser


class CategoryParser(BasicParser):
    """
    Parse <categories> section.

    Example XML

    <categories>
        <category>
            <category>Amino Acids</category>
            <mesh-id>D000602</mesh-id>
        </category>
    </categories>
    """

    def parse(
        self,
        drug: etree._Element
    ) -> List[DrugCategory]:
        """
        Parse all categories of one drug.

        Parameters
        ----------
        drug : etree._Element

        Returns
        -------
        List[DrugCategory]
        """

        results: List[DrugCategory] = []

        drug_id = self.get_drugbank_id(drug)

        category_nodes = self.find_all(
            drug,
            "db:categories/db:category"
        )

        for node in category_nodes:

            category_name = self.get_text(
                node,
                "db:category"
            )

            if not category_name:
                continue

            results.append(

                DrugCategory(

                    drug_id=drug_id,

                    category=category_name,

                    mesh_id=self.get_text(
                        node,
                        "db:mesh-id"
                    )

                )

            )

        return self.unique_by(
            results,
            lambda x: (
                x.drug_id,
                x.category,
                x.mesh_id
            )
        )

    def to_csv_rows(
        self,
        drug: etree._Element
    ) -> List[List]:
        """
        Convert parsed categories to CSV rows.

        CSV Format

        drug_id,category,mesh_id
        """

        rows = []

        for item in self.parse(drug):

            rows.append(

                [

                    item.drug_id,

                    item.category,

                    item.mesh_id

                ]

            )

        return rows