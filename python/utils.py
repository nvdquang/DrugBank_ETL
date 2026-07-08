"""
utils.py

Common utility functions for DrugBank ETL.

Author : Nguyen Vu Duy Quang
Version : 1.0
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation
from typing import Iterable, Optional, TypeVar

T = TypeVar("T")


# ==========================================================
# String Utilities
# ==========================================================

def clean_text(value: Optional[str]) -> str:
    """
    Clean text extracted from XML.

    - Convert None to ""
    - Strip leading/trailing spaces
    - Replace multiple spaces
    - Remove newline/tab characters
    """

    if value is None:
        return ""

    value = value.replace("\r", " ")
    value = value.replace("\n", " ")
    value = value.replace("\t", " ")

    value = " ".join(value.split())

    return value.strip()


# ==========================================================
# Float Utilities
# ==========================================================

def safe_float(value: Optional[str]) -> Optional[float]:
    """
    Safely convert string to float.
    """

    if value is None:
        return None

    value = clean_text(value)

    if not value:
        return None

    try:
        return float(value)
    except (ValueError, TypeError):
        return None


# ==========================================================
# Decimal Utilities
# ==========================================================

def safe_decimal(value: Optional[str]) -> Optional[Decimal]:
    """
    Safely convert string to Decimal.
    """

    if value is None:
        return None

    value = clean_text(value)

    if not value:
        return None

    try:
        return Decimal(value)
    except (InvalidOperation, TypeError):
        return None


# ==========================================================
# Integer Utilities
# ==========================================================

def safe_int(value: Optional[str]) -> Optional[int]:
    """
    Safely convert string to integer.
    """

    if value is None:
        return None

    value = clean_text(value)

    if not value:
        return None

    try:
        return int(value)
    except (ValueError, TypeError):
        return None


# ==========================================================
# XML Utilities
# ==========================================================

def xml_bool(value: Optional[str]) -> bool:
    """
    Convert DrugBank XML boolean value to Python bool.

    Supported values:

    - true
    - false
    - yes
    - no
    - 1
    - 0
    """

    if value is None:
        return False

    return clean_text(value).lower() in {
        "true",
        "yes",
        "1",
    }


# ==========================================================
# Empty Check
# ==========================================================

def is_empty(value: Optional[str]) -> bool:
    """
    Check whether a string is empty.
    """

    return clean_text(value) == ""


# ==========================================================
# List Utilities
# ==========================================================

def unique_list(items: Iterable[T]) -> list[T]:
    """
    Remove duplicated items while preserving order.
    """

    seen = set()
    result: list[T] = []

    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)

    return result


# ==========================================================
# CSV Utilities
# ==========================================================

def csv_value(value) -> str:
    """
    Convert value before writing CSV.

    None -> ""
    """

    if value is None:
        return ""

    return str(value)


# ==========================================================
# Debug Utilities
# ==========================================================

def print_title(title: str) -> None:
    """
    Print a section title.
    """

    print("=" * 60)
    print(title)
    print("=" * 60)


# ==========================================================
# Public API
# ==========================================================

__all__ = [
    "clean_text",
    "safe_float",
    "safe_decimal",
    "safe_int",
    "xml_bool",
    "is_empty",
    "unique_list",
    "csv_value",
    "print_title",
]