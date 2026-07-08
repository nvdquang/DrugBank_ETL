# Changelog

All notable changes to this project will be documented in this file.

This project follows:

* Semantic Versioning (SemVer)
* Keep a Changelog format

---

# [1.0.0] - 2026-06-30

## Initial Release

This is the first stable release of **DrugBank_ETL**.

The project provides a complete ETL pipeline for importing the official DrugBank XML database into MySQL.

---

## Added

### Project Structure

* Complete project directory structure
* Python package organization
* Cross-platform support (Windows / Linux)
* Configuration module
* Logging module
* Utility module

---

### XML Reader

Implemented XML streaming reader using **lxml.iterparse()**.

Features:

* Memory-efficient processing
* Namespace support
* UTF-8 support
* Large XML file support
* Generator-based reading

---

### CSV Export

Implemented automatic CSV generation.

Generated files include:

* drugs.csv
* drug_synonyms.csv
* drug_products.csv
* drug_external_identifiers.csv
* drug_groups_raw.csv
* drug_categories_raw.csv
* partners_raw.csv
* drug_interactions.csv
* drug_partner_interactions.csv

---

### Parsers

Implemented dedicated parsers:

* DrugParser
* GroupParser
* CategoryParser
* SynonymParser
* ProductParser
* ExternalIdentifierParser
* PartnerParser
* InteractionParser

---

### Database

Designed MySQL schema with 11 tables.

Tables:

* drugs
* groups
* categories
* partners
* drug_synonyms
* drug_products
* drug_external_identifiers
* drug_group_map
* drug_category_map
* drug_interactions
* drug_partner_interactions

---

### SQL Scripts

Implemented:

* create_database.sql
* pipeline.sql
* verify.sql

---

### CSV Manager

Implemented:

* Automatic CSV creation
* UTF-8 encoding
* Header generation
* Batch writing

---

### Import Pipeline

Implemented:

* export_csv.py
* import_mysql.py

Supported workflow:

DrugBank XML

↓

CSV

↓

MySQL

---

### Logging

Implemented:

* Console logging
* File logging
* UTF-8 logs
* Timestamp
* Log levels

---

### Verification

Implemented SQL verification scripts.

Checks include:

* Record count
* Foreign keys
* Missing records
* Duplicate records
* Mapping consistency

---

### Documentation

Added:

* README.md
* requirements.txt
* CHANGELOG.md

---

## Performance

Optimized for:

* DrugBank Full XML
* Low memory usage
* Streaming XML processing
* Batch CSV export
* Fast MySQL import

---

## Compatibility

Tested with:

Python

* 3.11
* 3.12

MySQL

* 8.0+

Operating Systems

* Windows 10
* Windows 11
* Ubuntu 22.04
* Ubuntu 24.04

---

## Known Limitations

Current version does not include:

* Incremental import
* Parallel parsing
* Automatic XML schema validation
* Automatic update detection
* Database migration tools

These features are planned for future releases.

---

## Future Roadmap

Version 1.1

Planned improvements:

* XML validation
* Incremental ETL
* Progress estimation
* Better logging
* Performance optimization

Version 2.0

Planned improvements:

* PostgreSQL support
* SQLite support
* Docker deployment
* REST API
* Web dashboard
* Automatic update checker

---

# Version History

| Version | Date       | Description            |
| ------- | ---------- | ---------------------- |
| 1.0.0   | 2026-06-30 | Initial stable release |
