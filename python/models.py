"""
models.py

Data Models for DrugBank ETL

This module defines all data models used during
XML parsing, CSV exporting, and MySQL importing.

Author : Nguyen Vu Duy Quang
Version : 1.0
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


# ==========================================================
# Main Drug
# ==========================================================

@dataclass(slots=True)
class Drug:
    """
    One row of table: drugs
    """

    drugbank_id: str

    name: str = ""
    description: str = ""
    cas_number: str = ""
    unii: str = ""

    average_mass: Optional[float] = None
    monoisotopic_mass: Optional[float] = None

    state: str = ""

    indication: str = ""
    pharmacodynamics: str = ""
    mechanism_of_action: str = ""

    toxicity: str = ""
    metabolism: str = ""
    absorption: str = ""

    half_life: str = ""
    protein_binding: str = ""


# ==========================================================
# Drug Group
# ==========================================================

@dataclass(slots=True)
class DrugGroup:
    """
    One row of drug_groups_raw.csv
    """

    drug_id: str
    group_name: str


# ==========================================================
# Drug Category
# ==========================================================

@dataclass(slots=True)
class DrugCategory:
    """
    One row of drug_categories_raw.csv
    """

    drug_id: str
    category: str
    mesh_id: Optional[str] = None


# ==========================================================
# Drug Synonym
# ==========================================================

@dataclass(slots=True)
class DrugSynonym:
    """
    One row of drug_synonyms.csv
    """

    drug_id: str
    synonym: str

    language: str = ""
    coder: str = ""


# ==========================================================
# Drug Product
# ==========================================================

@dataclass(slots=True)
class DrugProduct:
    """
    One row of drug_products.csv
    """

    drug_id: str

    name: str = ""
    labeller: str = ""
    ndc_id: str = ""

    dosage_form: str = ""
    strength: str = ""

    route: str = ""

    country: str = ""
    source: str = ""


# ==========================================================
# External Identifier
# ==========================================================

@dataclass(slots=True)
class ExternalIdentifier:
    """
    One row of drug_external_identifiers.csv
    """

    drug_id: str

    resource: str
    identifier: str


# ==========================================================
# Partner
# ==========================================================

@dataclass(slots=True)
class Partner:
    """
    One row of partners table
    """

    partner_id: str
    name: str = ""
    organism: str = ""
    uniprot_id: str = ""


# ==========================================================
# Drug - Partner Interaction
# ==========================================================

@dataclass(slots=True)
class DrugPartnerInteraction:
    """
    One row of drug_partner_interactions.csv
    """

    drug_id: str

    partner_id: str

    interaction_type: str

    known_action: Optional[str] = None

    action: str = ""


# ==========================================================
# Drug - Drug Interaction
# ==========================================================

@dataclass(slots=True)
class DrugInteraction:
    """
    One row of drug_interactions.csv
    """

    drug_id: str

    interact_drug_id: str

    description: str = ""


# ==========================================================
# Public Models
# ==========================================================

__all__ = [
    "Drug",
    "DrugGroup",
    "DrugCategory",
    "DrugSynonym",
    "DrugProduct",
    "ExternalIdentifier",
    "Partner",
    "DrugPartnerInteraction",
    "DrugInteraction",
]