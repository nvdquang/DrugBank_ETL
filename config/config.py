from pathlib import Path

# ==========================================================
# Project Paths
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

INPUT_DIR = DATA_DIR / "input"

# CSV export directory
OUTPUT_DIR = BASE_DIR / "csv"

CSV_DIR = OUTPUT_DIR

LOG_DIR = BASE_DIR / "logs"

SQL_DIR = BASE_DIR / "sql"

# ==========================================================
# XML
# ==========================================================

XML_FILE = INPUT_DIR / "drugbank_full.xml"

# ==========================================================
# MySQL
# ==========================================================

MYSQL_HOST = "localhost"

MYSQL_PORT = 3306

MYSQL_DATABASE = "drugbank_db"

MYSQL_USER = "root"

MYSQL_PASSWORD = "Qu@ngnvd123"

# ==========================================================
# CSV
# ==========================================================

CSV_ENCODING = "utf-8"

CSV_DELIMITER = ","

CSV_QUOTECHAR = '"'

CSV_NEWLINE = ""

# ==========================================================
# Logger
# ==========================================================

LOG_FILE = LOG_DIR / "drugbank_etl.log"

# ==========================================================
# Logging
# ==========================================================

LOG_LEVEL = "INFO"

# ==========================================================
# Performance
# ==========================================================

BATCH_SIZE = 5000

# ==========================================================
# Create Directories
# ==========================================================

INPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR.mkdir(parents=True, exist_ok=True)

SQL_DIR.mkdir(parents=True, exist_ok=True)