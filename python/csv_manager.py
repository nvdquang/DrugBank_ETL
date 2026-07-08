"""
csv_manager.py

CSV Manager for DrugBank ETL

Responsible for:
- Creating CSV files
- Writing headers
- Buffered writing
- Safe file closing
- Context manager support

Author : Nguyen Vu Duy Quang
Version : 1.0
"""

from __future__ import annotations

import csv
from typing import Any

from config.config import (
    OUTPUT_DIR,
    CSV_ENCODING,
    CSV_DELIMITER,
    CSV_QUOTECHAR,
    CSV_NEWLINE,
    BATCH_SIZE,
)

from python.logger import logger
from python.utils import csv_value


class CSVManager:
    """
    CSV Writer Manager.

    Example
    -------
    csv = CSVManager()

    csv.register(
        "drugs",
        [
            "drugbank_id",
            "name"
        ]
    )

    csv.write(
        "drugs",
        [
            "DB00001",
            "Lepirudin"
        ]
    )

    csv.close()
    """

    def __init__(self):

        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        self.files: dict[str, Any] = {}

        self.writers: dict[str, csv.writer] = {}

        self.buffers: dict[str, list[list[Any]]] = {}

    # ======================================================
    # Register CSV
    # ======================================================

    def register(
        self,
        filename: str,
        header: list[str],
    ) -> None:

        filepath = OUTPUT_DIR / f"{filename}.csv"

        f = open(
            filepath,
            mode="w",
            encoding=CSV_ENCODING,
            newline=CSV_NEWLINE,
        )

        writer = csv.writer(
            f,
            delimiter=CSV_DELIMITER,
            quotechar=CSV_QUOTECHAR,
            quoting=csv.QUOTE_MINIMAL,
        )

        writer.writerow(header)

        self.files[filename] = f
        self.writers[filename] = writer
        self.buffers[filename] = []

        logger.info(f"Created CSV: {filepath.name}")

    # ======================================================
    # Write One Row
    # ======================================================

    def write(
        self,
        filename: str,
        row: list[Any],
    ) -> None:

        if filename not in self.buffers:
            raise ValueError(f"CSV not registered: {filename}")

        self.buffers[filename].append(row)

        if len(self.buffers[filename]) >= BATCH_SIZE:
            self.flush(filename)

    # ======================================================
    # Write Multiple Rows
    # ======================================================

    def write_many(
        self,
        filename: str,
        rows: list[list[Any]],
    ) -> None:

        for row in rows:
            self.write(filename, row)

    # ======================================================
    # Flush Buffer
    # ======================================================

    def flush(
        self,
        filename: str,
    ) -> None:

        if filename not in self.buffers:
            return

        buffer = self.buffers[filename]

        if not buffer:
            return

        self.writers[filename].writerows(
            [
                [csv_value(value) for value in row]
                for row in buffer
            ]
        )

        logger.debug(
            f"{filename}: {len(buffer)} rows written."
        )

        self.buffers[filename].clear()

    # ======================================================
    # Flush All
    # ======================================================

    def flush_all(self) -> None:

        for filename in list(self.buffers.keys()):
            self.flush(filename)

    # ======================================================
    # Close All
    # ======================================================

    def close_all(self) -> None:

        self.flush_all()

        for filename, file in self.files.items():

            try:
                file.close()
                logger.info(f"Closed CSV: {filename}.csv")
            except Exception as ex:
                logger.warning(
                    f"Cannot close {filename}.csv : {ex}"
                )

        self.files.clear()
        self.writers.clear()
        self.buffers.clear()

    # ======================================================
    # Backward Compatibility
    # ======================================================

    def close(self) -> None:
        """
        Alias of close_all().
        """

        self.close_all()

    # ======================================================
    # Context Manager
    # ======================================================

    def __enter__(self):

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback,
    ):

        self.close_all()


__all__ = [
    "CSVManager",
]