"""
export_csv.py

Export DrugBank XML to CSV files.

Author : Nguyen Vu Duy Quang
Version : 1.0
"""

from __future__ import annotations

from tqdm import tqdm

from config.config import XML_FILE

from python.logger import logger
from python.csv_manager import CSVManager
from python.xml_reader import XMLReader

from python.parsers.drug_parser import DrugParser
from python.parsers.group_parser import GroupParser
from python.parsers.category_parser import CategoryParser
from python.parsers.synonym_parser import SynonymParser
from python.parsers.product_parser import ProductParser
from python.parsers.external_identifier_parser import (
    ExternalIdentifierParser,
)
from python.parsers.partner_parser import PartnerParser
from python.parsers.interaction_parser import InteractionParser


# ==========================================================
# CSV Headers
# ==========================================================

CSV_HEADERS = {

    "drugs": [
        "drugbank_id",
        "name",
        "description",
        "cas_number",
        "unii",
        "average_mass",
        "monoisotopic_mass",
        "state",
        "indication",
        "pharmacodynamics",
        "mechanism_of_action",
        "toxicity",
        "metabolism",
        "absorption",
        "half_life",
        "protein_binding",
    ],

    "drug_groups_raw": [
        "drug_id",
        "group_name",
    ],

    "drug_categories_raw": [
        "drug_id",
        "category",
        "mesh_id",
    ],

    "drug_synonyms": [
        "drug_id",
        "synonym",
        "language",
        "coder",
    ],

    "drug_products": [
        "drug_id",
        "name",
        "labeller",
        "ndc_id",
        "dosage_form",
        "strength",
        "route",
        "country",
        "source",
    ],

    "drug_external_identifiers": [
        "drug_id",
        "resource",
        "identifier",
    ],

    "partners_raw": [
        "partner_id",
        "name",
        "organism",
        "uniprot_id",
    ],

    "drug_interactions": [
        "drug_id",
        "interact_drug_id",
        "description",
    ],

    "drug_partner_interactions": [
        "drug_id",
        "partner_id",
        "interaction_type",
        "known_action",
        "action",
    ],
}


# ==========================================================
# Main
# ==========================================================

def main():

    logger.info("=" * 60)
    logger.info("DrugBank ETL - Export CSV")
    logger.info("=" * 60)

    logger.info(f"XML File : {XML_FILE}")

    reader = XMLReader(XML_FILE)

    with CSVManager() as csv:

        # --------------------------------------------------
        # Register CSV files
        # --------------------------------------------------

        for filename, header in CSV_HEADERS.items():

            csv.register(
                filename,
                header,
            )

        # --------------------------------------------------
        # Create Parsers
        # --------------------------------------------------

        drug_parser = DrugParser()

        group_parser = GroupParser()

        category_parser = CategoryParser()

        synonym_parser = SynonymParser()

        product_parser = ProductParser()

        external_parser = ExternalIdentifierParser()

        partner_parser = PartnerParser()

        interaction_parser = InteractionParser()

        total = 0

        logger.info("Start parsing DrugBank XML...")
            # --------------------------------------------------
        # Parse XML
        # --------------------------------------------------

        for drug in tqdm(
            reader.iter_drugs(),
            desc="Parsing DrugBank",
            unit="drug",
        ):

            total += 1

            try:

                # ------------------------------------------
                # drugs
                # ------------------------------------------

                csv.write(
                    "drugs",
                    drug_parser.to_csv_row(drug),
                )

                # ------------------------------------------
                # groups
                # ------------------------------------------

                csv.write_many(
                    "drug_groups_raw",
                    group_parser.to_csv_rows(drug),
                )

                # ------------------------------------------
                # categories
                # ------------------------------------------

                csv.write_many(
                    "drug_categories_raw",
                    category_parser.to_csv_rows(drug),
                )

                # ------------------------------------------
                # synonyms
                # ------------------------------------------

                csv.write_many(
                    "drug_synonyms",
                    synonym_parser.to_csv_rows(drug),
                )

                # ------------------------------------------
                # products
                # ------------------------------------------

                csv.write_many(
                    "drug_products",
                    product_parser.to_csv_rows(drug),
                )

                # ------------------------------------------
                # external identifiers
                # ------------------------------------------

                csv.write_many(
                    "drug_external_identifiers",
                    external_parser.to_csv_rows(drug),
                )

                # ------------------------------------------
                # partners
                # ------------------------------------------

                csv.write_many(
                    "partners_raw",
                    partner_parser.to_csv_rows(drug),
                )

                # ------------------------------------------
                # interactions
                # ------------------------------------------

                drug_rows, partner_rows = (
                    interaction_parser.to_csv_rows(drug)
                )

                csv.write_many(
                    "drug_interactions",
                    drug_rows,
                )

                csv.write_many(
                    "drug_partner_interactions",
                    partner_rows,
                )

            except Exception:

                logger.exception(
                    "Failed to parse one drug record."
                )

                continue

            # ----------------------------------------------
            # Progress
            # ----------------------------------------------

            if total % 5000 == 0:

                logger.info(
                    f"Processed {total:,} drugs..."
                )

        # --------------------------------------------------
        # Summary
        # --------------------------------------------------

        logger.info("-" * 60)
        logger.info(f"Total Drugs Processed : {total:,}")
        logger.info("CSV Export Completed Successfully")
        logger.info("-" * 60)


# ==========================================================
# Entry Point
# ==========================================================

if __name__ == "__main__":

    main()