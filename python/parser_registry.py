from python.parsers.drug_parser import DrugParser
from python.parsers.group_parser import GroupParser
from python.parsers.category_parser import CategoryParser
from python.parsers.synonym_parser import SynonymParser
from python.parsers.product_parser import ProductParser
from python.parsers.external_identifier_parser import ExternalIdentifierParser
from python.parsers.partner_parser import PartnerParser
from python.parsers.interaction_parser import InteractionParser

PARSERS = [

    DrugParser(),

    GroupParser(),

    CategoryParser(),

    SynonymParser(),

    ProductParser(),

    ExternalIdentifierParser(),

    PartnerParser(),

    InteractionParser(),

]