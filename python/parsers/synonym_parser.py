"""
synonym_parser.py

Parse Drug Synonyms from DrugBank XML.

Output:
    drug_synonyms.csv

Columns:
    drug_id
    synonym
    language
    coder

Author : Nguyen Vu Duy Quang
Version : 1.1
"""

from __future__ import annotations

from typing import List

from lxml import etree

from python.models import DrugSynonym
from python.parsers.basic_parser import BasicParser


class SynonymParser(BasicParser):
    """
    Parse drug synonyms.

    Example XML

    <synonyms>
        <synonym language="English" coder="DrugBank">
            Lepirudin
        </synonym>

        <synonym language="French">
            Refludan
        </synonym>
    </synonyms>
    """

    def parse(
        self,
        drug: etree._Element
    ) -> List[DrugSynonym]:
        """
        Parse all synonyms of one drug.

        Parameters
        ----------
        drug : etree._Element

        Returns
        -------
        List[DrugSynonym]
        """

        results: List[DrugSynonym] = []

        drug_id = self.get_drugbank_id(drug)

        synonym_nodes = self.find_all(
            drug,
            "db:synonyms/db:synonym"
        )

        for node in synonym_nodes:

            synonym = self.get_text(
                node,
                "."
            )

            if not synonym:
                continue

            results.append(

                DrugSynonym(

                    drug_id=drug_id,

                    synonym=synonym,

                    language=self.get_attribute(
                        node,
                        "language"
                    ),

                    coder=self.get_attribute(
                        node,
                        "coder"
                    )

                )

            )

        return self.unique_by(
            results,
            lambda x: (
                x.drug_id,
                x.synonym,
                x.language,
                x.coder
            )
        )

    def to_csv_rows(
        self,
        drug: etree._Element
    ) -> List[List]:
        """
        Convert parsed synonyms to CSV rows.

        CSV Format

        drug_id,synonym,language,coder
        """

        rows = []

        for item in self.parse(drug):

            rows.append(

                [

                    item.drug_id,

                    item.synonym,

                    item.language,

                    item.coder

                ]

            )

        return rows