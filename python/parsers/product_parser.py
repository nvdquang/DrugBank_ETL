"""
product_parser.py

Parse Drug Products from DrugBank XML.

Output:
    drug_products.csv

Columns:
    drug_id
    name
    labeller
    ndc_id
    dosage_form
    strength
    route
    country
    source

Author : Nguyen Vu Duy Quang
Version : 1.1
"""

from __future__ import annotations

from typing import List

from lxml import etree

from python.models import DrugProduct
from python.parsers.basic_parser import BasicParser


class ProductParser(BasicParser):
    """
    Parse commercial products of a drug.

    Example XML

    <products>

        <product>

            <name>Refludan</name>

            <labeller>Bayer</labeller>

            <ndc-id>...</ndc-id>

            <dosage-form>Injection</dosage-form>

            <strength>50 mg</strength>

            <route>Intravenous</route>

            <country>US</country>

            <source>FDA</source>

        </product>

    </products>
    """

    def parse(
        self,
        drug: etree._Element
    ) -> List[DrugProduct]:
        """
        Parse all products of one drug.

        Parameters
        ----------
        drug : etree._Element

        Returns
        -------
        List[DrugProduct]
        """

        results: List[DrugProduct] = []

        drug_id = self.get_drugbank_id(drug)

        product_nodes = self.find_all(
            drug,
            "db:products/db:product"
        )

        for node in product_nodes:

            product = DrugProduct(

                drug_id=drug_id,

                name=self.get_text(
                    node,
                    "db:name"
                ),

                labeller=self.get_text(
                    node,
                    "db:labeller"
                ),

                ndc_id=self.get_text(
                    node,
                    "db:ndc-id"
                ),

                dosage_form=self.get_text(
                    node,
                    "db:dosage-form"
                ),

                strength=self.get_text(
                    node,
                    "db:strength"
                ),

                route=self.get_text(
                    node,
                    "db:route"
                ),

                country=self.get_text(
                    node,
                    "db:country"
                ),

                source=self.get_text(
                    node,
                    "db:source"
                )

            )

            # Skip completely empty product
            if (
                product.name == ""
                and product.labeller == ""
                and product.ndc_id == ""
            ):
                continue

            results.append(product)

        return self.unique_by(
            results,
            lambda x: (
                x.drug_id,
                x.name,
                x.labeller,
                x.ndc_id,
                x.dosage_form,
                x.strength,
                x.route,
                x.country,
                x.source
            )
        )

    def to_csv_rows(
        self,
        drug: etree._Element
    ) -> List[List]:
        """
        Convert parsed products to CSV rows.

        CSV Format

        drug_id,
        name,
        labeller,
        ndc_id,
        dosage_form,
        strength,
        route,
        country,
        source
        """

        rows = []

        for item in self.parse(drug):

            rows.append(

                [

                    item.drug_id,

                    item.name,

                    item.labeller,

                    item.ndc_id,

                    item.dosage_form,

                    item.strength,

                    item.route,

                    item.country,

                    item.source

                ]

            )

        return rows