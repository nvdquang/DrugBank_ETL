"""
logger.py

Logging module for DrugBank ETL.

Responsible for:
- Console logging
- File logging
- UTF-8 support
- Singleton logger

Author : Nguyen Vu Duy Quang
Version : 1.0
"""

from __future__ import annotations

import logging

from config.config import (
    LOG_DIR,
    LOG_FILE,
    LOG_LEVEL,
)


# ==========================================================
# Logger Factory
# ==========================================================

def get_logger(name: str = "DrugBankETL") -> logging.Logger:
    """
    Create and return a configured logger.

    Parameters
    ----------
    name : str
        Logger name.

    Returns
    -------
    logging.Logger
    """

    logger = logging.getLogger(name)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    logger.setLevel(
        getattr(logging, LOG_LEVEL.upper(), logging.INFO)
    )

    logger.propagate = False

    # Ensure log directory exists
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # ======================================================
    # Console Handler
    # ======================================================

    console_handler = logging.StreamHandler()

    console_handler.setLevel(logging.INFO)

    console_handler.setFormatter(formatter)

    # ======================================================
    # File Handler
    # ======================================================

    file_handler = logging.FileHandler(
        filename=LOG_FILE,
        mode="a",
        encoding="utf-8",
        delay=True
    )

    file_handler.setLevel(
        getattr(logging, LOG_LEVEL.upper(), logging.INFO)
    )

    file_handler.setFormatter(formatter)

    # ======================================================
    # Register Handlers
    # ======================================================

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    logger.debug("Logger initialized.")

    return logger


# ==========================================================
# Global Logger
# ==========================================================

logger = get_logger()


# ==========================================================
# Public API
# ==========================================================

__all__ = [
    "logger",
    "get_logger",
]