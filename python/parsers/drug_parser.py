"""
drug_parser.py

Parse the main Drug information from DrugBank XML.

Output:
    drugs.csv

Author : Nguyen Vu Duy Quang
Version : 1.0
"""

from __future__ import annotations

from lxml import etree

from python.models import Drug
from python.parsers.basic_parser import BasicParser

__all__ = [
    "DrugParser",
]


class DrugParser(BasicParser):
    """
    Parse the main drug information.

    XML

        <drug>
            ...
        </drug>

    →

    drugs.csv
    """

    def parse(
        self,
        drug: etree._Element,
    ) -> Drug:
        """
        Parse one DrugBank <drug> element into a Drug model.
        """

        return Drug(

            drugbank_id=self.get_drugbank_id(drug),

            name=self.get_name(drug),

            description=self.get_description(drug),

            cas_number=self.get_text(
                drug,
                "db:cas-number",
            ),

            unii=self.get_text(
                drug,
                "db:unii",
            ),

            average_mass=self.get_float(
                drug,
                "db:average-mass",
            ),

            monoisotopic_mass=self.get_float(
                drug,
                "db:monoisotopic-mass",
            ),

            state=self.get_text(
                drug,
                "db:state",
            ),

            indication=self.get_text(
                drug,
                "db:indication",
            ),

            pharmacodynamics=self.get_text(
                drug,
                "db:pharmacodynamics",
            ),

            mechanism_of_action=self.get_text(
                drug,
                "db:mechanism-of-action",
            ),

            toxicity=self.get_text(
                drug,
                "db:toxicity",
            ),

            metabolism=self.get_text(
                drug,
                "db:metabolism",
            ),

            absorption=self.get_text(
                drug,
                "db:absorption",
            ),

            half_life=self.get_text(
                drug,
                "db:half-life",
            ),

            protein_binding=self.get_text(
                drug,
                "db:protein-binding",
            ),
        )

    def to_csv_row(
        self,
        drug: etree._Element,
    ) -> list:
        """
        Convert a Drug model into a CSV row.
        """

        item = self.parse(drug)

        return [

            item.drugbank_id,

            item.name,

            item.description,

            item.cas_number,

            item.unii,

            item.average_mass,

            item.monoisotopic_mass,

            item.state,

            item.indication,

            item.pharmacodynamics,

            item.mechanism_of_action,

            item.toxicity,

            item.metabolism,

            item.absorption,

            item.half_life,

            item.protein_binding,
        ]