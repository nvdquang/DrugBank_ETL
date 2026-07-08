"""
import_mysql.py

Production MySQL Importer
for DrugBank ETL

Author  : Nguyen Vu Duy Quang
Version : 3.0
"""

from __future__ import annotations

import time
from pathlib import Path

import mysql.connector
from mysql.connector import Error

from config.config import (
    CSV_DIR,
    MYSQL_HOST,
    MYSQL_PORT,
    MYSQL_DATABASE,
    MYSQL_USER,
    MYSQL_PASSWORD,
)

from python.logger import logger


# ==========================================================
# Database Importer
# ==========================================================

class DatabaseImporter:
    """
    Production MySQL importer.

    Responsibilities
    ----------------
    - Connect MySQL
    - Import every CSV
    - Build mapping tables
    - Verify imported rows
    - Rollback on error
    """

    def __init__(self):

        self.conn = None
        self.cursor = None

    # ======================================================
    # Connection
    # ======================================================

    def connect(self):

        logger.info("=" * 60)
        logger.info("DrugBank MySQL Import")
        logger.info("=" * 60)

        self.conn = mysql.connector.connect(

            host=MYSQL_HOST,
            port=MYSQL_PORT,

            user=MYSQL_USER,
            password=MYSQL_PASSWORD,

            database=MYSQL_DATABASE,

            allow_local_infile=True,

            autocommit=False,

            charset="utf8mb4"

        )

        self.cursor = self.conn.cursor()

        logger.info("Connected to MySQL.")

    def disconnect(self):

        try:

            if self.cursor is not None:
                self.cursor.close()

        except Exception:
            pass

        try:

            if self.conn is not None:
                self.conn.close()

        except Exception:
            pass

        logger.info("Connection closed.")

    # ======================================================
    # Transaction
    # ======================================================

    def commit(self):

        self.conn.commit()

    def rollback(self):

        self.conn.rollback()

    # ======================================================
    # Execute SQL
    # ======================================================

    def execute(
        self,
        sql: str,
        params=None
    ):

        self.cursor.execute(
            sql,
            params
        )

        #
        # Consume every result set
        #
        # Prevent:
        # InternalError: Unread result found
        #

        while True:

            try:

                if self.cursor.with_rows:
                    self.cursor.fetchall()

                if not self.cursor.nextset():
                    break

            except Exception:
                break

    # ======================================================
    # Execute Query
    # ======================================================

    def query(
        self,
        sql: str,
        params=None
    ):

        self.cursor.execute(
            sql,
            params
        )

        rows = self.cursor.fetchall()

        try:

            while self.cursor.nextset():

                if self.cursor.with_rows:
                    self.cursor.fetchall()

        except Exception:
            pass

        return rows

    # ======================================================
    # Execute Scalar
    # ======================================================

    def scalar(
        self,
        sql: str,
        params=None
    ):

        rows = self.query(
            sql,
            params
        )

        if not rows:
            return 0

        return rows[0][0]

    # ======================================================
    # Warning
    # ======================================================

    def show_warnings(
        self,
        limit: int = 20
    ):

        try:

            self.cursor.execute(
                f"SHOW WARNINGS LIMIT {limit}"
            )

            rows = self.cursor.fetchall()

            if rows:

                logger.warning("MySQL warnings:")

                for level, code, message in rows:

                    logger.warning(
                        f"{level} {code}: {message}"
                    )

        except Exception:

            pass

    # ======================================================
    # Verify
    # ======================================================

    def verify_table(
        self,
        table_name: str
    ) -> int:

        total = self.scalar(

            f"SELECT COUNT(*) FROM `{table_name}`"

        )

        logger.info(

            f"{table_name:<35}{total:,}"

        )

        return total

    # ======================================================
    # Print Section
    # ======================================================

    def section(
        self,
        title: str
    ):

        logger.info("")
        logger.info("-" * 60)
        logger.info(title)
        logger.info("-" * 60)
    
        # ======================================================
    # Execute Non Query
    # ======================================================

    def execute_non_query(
        self,
        sql: str,
        title: str = ""
    ):

        if title:
            self.section(title)

        start = time.perf_counter()

        self.execute(sql)

        elapsed = time.perf_counter() - start

        logger.info(
            f"Completed in {elapsed:.2f} sec"
        )

    # ======================================================
    # Disable Constraints
    # ======================================================

    def disable_constraints(self):

        logger.info(
            "Disable foreign key checks..."
        )

        self.execute(
            "SET FOREIGN_KEY_CHECKS = 0"
        )

        self.execute(
            "SET UNIQUE_CHECKS = 0"
        )

        try:
            self.execute(
                "SET SQL_LOG_BIN = 0"
            )
        except Exception:
            #
            # SQL_LOG_BIN requires SUPER privilege
            #
            pass

    # ======================================================
    # Enable Constraints
    # ======================================================

    def enable_constraints(self):

        logger.info(
            "Enable foreign key checks..."
        )

        try:
            self.execute(
                "SET SQL_LOG_BIN = 1"
            )
        except Exception:
            pass

        self.execute(
            "SET UNIQUE_CHECKS = 1"
        )

        self.execute(
            "SET FOREIGN_KEY_CHECKS = 1"
        )

    # ======================================================
    # Truncate Table
    # ======================================================

    def truncate(
        self,
        table_name: str
    ):

        self.execute(

            f"TRUNCATE TABLE `{table_name}`"

        )

    # ======================================================
    # Load CSV
    # ======================================================

    def load_csv(

        self,

        table_name: str,

        csv_name: str,

        columns: list[str]

    ):

        csv_file = (

            CSV_DIR /

            f"{csv_name}.csv"

        ).resolve()

        if not csv_file.exists():

            raise FileNotFoundError(

                csv_file

            )

        self.section(

            f"Import {csv_file.name}"

        )

        start = time.perf_counter()

        sql = f"""
LOAD DATA LOCAL INFILE '{str(csv_file).replace("\\\\","/")}'
INTO TABLE `{table_name}`
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
ESCAPED BY '"'
LINES TERMINATED BY '\\n'
IGNORE 1 ROWS
(
{",".join(columns)}
)
"""

        self.execute(sql)

        elapsed = (

            time.perf_counter()

            - start

        )

        logger.info(

            f"Imported in {elapsed:.2f} sec"

        )

        self.show_warnings()

        self.verify_table(

            table_name

        )

    # ======================================================
    # Load Temporary CSV
    # ======================================================

    def load_tmp_csv(

        self,

        table_name: str,

        csv_name: str,

        columns: list[str]

    ):

        self.truncate(

            table_name

        )

        self.load_csv(

            table_name,

            csv_name,

            columns

        )
        # ======================================================
    # Import Drugs
    # ======================================================

    def import_drugs(self):

        self.load_csv(

            table_name="drugs",

            csv_name="drugs",

            columns=[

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
                "protein_binding"

            ]

        )

    # ======================================================
    # Import Drug Groups
    # ======================================================

    def import_groups(self):

        #
        # Step 1
        # Load raw CSV
        #

        self.load_tmp_csv(

            table_name="tmp_groups",

            csv_name="drug_groups_raw",

            columns=[

                "drug_id",

                "group_name"

            ]

        )

        #
        # Step 2
        # Insert master groups
        #

        self.execute_non_query(

            """
INSERT IGNORE INTO `groups`
(
    name
)
SELECT DISTINCT
    group_name
FROM
    tmp_groups
WHERE
    group_name IS NOT NULL
AND
    group_name <> '';
            """,

            "Create Groups"

        )

        #
        # Step 3
        # Create mapping
        #

        self.execute_non_query(

            """
INSERT IGNORE INTO drug_group_map
(
    drug_id,
    group_id
)

SELECT

    tg.drug_id,

    g.id

FROM

    tmp_groups tg

INNER JOIN `groups` g

ON

    tg.group_name = g.name;
            """,

            "Create Drug Group Mapping"

        )

        #
        # Step 4
        # Statistics
        #

        self.verify_table(

            "groups"

        )

        self.verify_table(

            "drug_group_map"

        )

        #
        # Step 5
        # Cleanup
        #

        self.truncate(

            "tmp_groups"

        )
        # ======================================================
    # Import Categories
    # ======================================================

    def import_categories(self):

        #
        # Step 1
        # Load raw CSV
        #

        self.load_tmp_csv(

            table_name="tmp_categories",

            csv_name="drug_categories_raw",

            columns=[

                "drug_id",

                "category",

                "mesh_id"

            ]

        )

        #
        # Step 2
        # Insert Categories
        #

        self.execute_non_query(

            """
INSERT IGNORE INTO categories
(
    category,
    mesh_id
)
SELECT DISTINCT

    category,

    mesh_id

FROM tmp_categories

WHERE

    category IS NOT NULL

AND

    category <> '';
            """,

            "Create Categories"

        )

        #
        # Step 3
        # Mapping
        #

        self.execute_non_query(

            """
INSERT IGNORE INTO drug_category_map
(
    drug_id,
    category_id
)

SELECT

    tc.drug_id,

    c.id

FROM

    tmp_categories tc

INNER JOIN categories c

ON

    tc.category = c.category;
            """,

            "Create Drug Category Mapping"

        )

        #
        # Step 4
        #

        self.verify_table(

            "categories"

        )

        self.verify_table(

            "drug_category_map"

        )

        #
        # Step 5
        #

        self.truncate(

            "tmp_categories"

        )

    # ======================================================
    # Import Synonyms
    # ======================================================

    def import_synonyms(self):

        self.load_csv(

            table_name="drug_synonyms",

            csv_name="drug_synonyms",

            columns=[

                "drug_id",

                "synonym",

                "language",

                "coder"

            ]

        )
        # ======================================================
    # Import Products
    # ======================================================

    def import_products(self):

        self.load_csv(

            table_name="drug_products",

            csv_name="drug_products",

            columns=[

                "drug_id",

                "name",

                "labeller",

                "ndc_id",

                "dosage_form",

                "strength",

                "route",

                "country",

                "source"

            ]

        )

    # ======================================================
    # Import External Identifiers
    # ======================================================

    def import_external_identifiers(self):

        self.load_csv(

            table_name="drug_external_identifiers",

            csv_name="drug_external_identifiers",

            columns=[

                "drug_id",

                "resource",

                "identifier"

            ]

        )

    # ======================================================
    # Import Partners
    # ======================================================

    def import_partners(self):

        self.load_csv(

            table_name="partners",

            csv_name="partners_raw",

            columns=[

                "partner_id",

                "name",

                "organism",

                "uniprot_id"

            ]

        )

    # ======================================================
    # Import Master Data
    # ======================================================

    def import_master_tables(self):

        self.import_drugs()

        self.import_groups()

        self.import_categories()

        self.import_synonyms()

        self.import_products()

        self.import_external_identifiers()

        self.import_partners()

        logger.info("")

        logger.info("=" * 60)

        logger.info("Master data imported successfully.")

        logger.info("=" * 60)

    