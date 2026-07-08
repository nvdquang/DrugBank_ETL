"""
basic_parser.py

Base parser for DrugBank XML parsers.

Provides common helper methods for all parser modules.

Author : Nguyen Vu Duy Quang
Version : 1.2
"""

from __future__ import annotations

from typing import Callable, Iterable, List, Optional, TypeVar

from lxml import etree

from python.xml_reader import XMLReader, NS
from python.utils import (
    clean_text,
    safe_float,
    safe_int,
)

T = TypeVar("T")


class BasicParser:
    """
    Base class for all DrugBank XML parsers.

    Child classes:
        - DrugParser
        - GroupParser
        - CategoryParser
        - SynonymParser
        - ProductParser
        - ExternalIdentifierParser
        - PartnerParser
        - InteractionParser
    """

    def __init__(self):

        self.reader = XMLReader()

    # ======================================================
    # XML Helper Functions
    # ======================================================

    @staticmethod
    def get_text(
        parent: etree._Element,
        xpath: str,
        default: str = ""
    ) -> str:
        """
        Get text from an XML node.

        Returns cleaned string.
        """

        text = XMLReader.find_text(
            parent,
            xpath,
            default
        )

        return clean_text(text)

    @staticmethod
    def get_float(
        parent: etree._Element,
        xpath: str
    ) -> Optional[float]:
        """
        Read float value.
        """

        value = XMLReader.find_text(
            parent,
            xpath
        )

        return safe_float(value)

    @staticmethod
    def get_int(
        parent: etree._Element,
        xpath: str
    ) -> Optional[int]:
        """
        Read integer value.
        """

        value = XMLReader.find_text(
            parent,
            xpath
        )

        return safe_int(value)

    @staticmethod
    def get_attribute(
        element: etree._Element,
        attribute: str,
        default: str = ""
    ) -> str:
        """
        Read XML attribute safely.
        """

        return XMLReader.get_attribute(
            element,
            attribute,
            default
        )

    @staticmethod
    def find(
        parent: etree._Element,
        xpath: str
    ) -> Optional[etree._Element]:
        """
        Find first XML node.
        """

        return parent.find(
            xpath,
            namespaces=NS
        )

    @staticmethod
    def find_all(
        parent: etree._Element,
        xpath: str
    ) -> List[etree._Element]:
        """
        Find all XML nodes.
        """

        return parent.findall(
            xpath,
            namespaces=NS
        )

    # ======================================================
    # Frequently Used Helpers
    # ======================================================

    def get_drugbank_id(
        self,
        drug: etree._Element
    ) -> str:
        """
        Get primary DrugBank ID.

        DrugBank XML stores IDs like:

        <drugbank-id primary="true">DB00001</drugbank-id>
        """

        ids = self.find_all(
            drug,
            "db:drugbank-id"
        )

        for node in ids:

            if self.get_attribute(node, "primary") == "true":

                return self.get_text(
                    node,
                    "."
                )

        if ids:

            return self.get_text(
                ids[0],
                "."
            )

        return ""

    def get_name(
        self,
        drug: etree._Element
    ) -> str:
        """
        Get drug name.
        """

        return self.get_text(
            drug,
            "db:name"
        )

    def get_description(
        self,
        drug: etree._Element
    ) -> str:
        """
        Get description.
        """

        return self.get_text(
            drug,
            "db:description"
        )

    # ======================================================
    # Utility
    # ======================================================

    @staticmethod
    def has_node(
        parent: etree._Element,
        xpath: str
    ) -> bool:
        """
        Check whether an XML node exists.
        """

        return parent.find(
            xpath,
            namespaces=NS
        ) is not None

    @staticmethod
    def has_text(
        parent: etree._Element,
        xpath: str
    ) -> bool:
        """
        Check whether an XML node contains text.
        """

        text = XMLReader.find_text(
            parent,
            xpath
        )

        return bool(clean_text(text))

    @staticmethod
    def children(
        parent: etree._Element,
        xpath: str
    ) -> List[etree._Element]:
        """
        Alias of find_all().
        """

        return parent.findall(
            xpath,
            namespaces=NS
        )

    # ======================================================
    # Collection Utilities
    # ======================================================

    @staticmethod
    def unique_by(
        items: Iterable[T],
        key_func: Callable[[T], tuple]
    ) -> List[T]:
        """
        Remove duplicated objects while preserving order.
        """

        seen = set()
        results: List[T] = []

        for item in items:

            key = key_func(item)

            if key in seen:
                continue

            seen.add(key)
            results.append(item)

        return results