"""
xml_reader.py

Streaming XML Reader for DrugBank XML.

This module reads the DrugBank XML file using lxml.etree.iterparse()
to avoid loading the entire XML into memory.

Author : Nguyen Vu Duy Quang
Version : 1.0
"""

from __future__ import annotations

from pathlib import Path
from typing import Generator

from lxml import etree

from config.config import XML_FILE
from python.logger import logger

# ==========================================================
# DrugBank XML Namespace
# ==========================================================

NAMESPACE = "http://www.drugbank.ca"

NS = {
    "db": NAMESPACE
}

DRUG_TAG = f"{{{NAMESPACE}}}drug"

__all__ = [
    "XMLReader",
    "NS",
    "NAMESPACE",
]


class XMLReader:
    """
    Streaming XML Reader based on lxml.iterparse().
    """

    def __init__(self, xml_file: Path = XML_FILE):

        self.xml_file = Path(xml_file)

        if not self.xml_file.exists():
            raise FileNotFoundError(
                f"DrugBank XML not found:\n{self.xml_file}"
            )

        logger.info(f"DrugBank XML : {self.xml_file}")

    # ======================================================
    # Iterator
    # ======================================================

    def iter_drugs(self) -> Generator[etree._Element, None, None]:
        """
        Iterate through all <drug> elements.

        Yields
        ------
        etree._Element
        """

        context = etree.iterparse(
            str(self.xml_file),
            events=("end",),
            tag=DRUG_TAG,
            recover=True,
            huge_tree=True,
            remove_blank_text=True,
        )

        count = 0

        for _, element in context:

            count += 1

            yield element

            # -------------------------------------------------
            # Release memory immediately
            # -------------------------------------------------

            element.clear()

            while element.getprevious() is not None:
                del element.getparent()[0]

        del context

        logger.info(f"Total drugs parsed : {count}")

    # ======================================================
    # XML Helper
    # ======================================================

    @staticmethod
    def find_text(
        parent: etree._Element,
        xpath: str,
        default: str = "",
    ) -> str:
        """
        Safe version of findtext().
        """

        node = parent.find(xpath, namespaces=NS)

        if node is None:
            return default

        if node.text is None:
            return default

        return node.text.strip()

    @staticmethod
    def find_all(
        parent: etree._Element,
        xpath: str,
    ):
        """
        Shortcut of findall().
        """

        return parent.findall(
            xpath,
            namespaces=NS,
        )

    @staticmethod
    def get_attribute(
        element: etree._Element,
        attribute: str,
        default: str = "",
    ) -> str:
        """
        Safe attribute reader.
        """

        if element is None:
            return default

        return element.attrib.get(attribute, default)


# ==========================================================
# Test
# ==========================================================

def main():

    reader = XMLReader()

    count = 0

    for drug in reader.iter_drugs():

        count += 1

        print(
            drug.attrib.get("id", ""),
            XMLReader.find_text(drug, "db:name")
        )

        if count >= 10:
            break

    print(f"\nDisplayed {count} drugs.")


if __name__ == "__main__":
    main()