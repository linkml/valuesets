"""
Darwin Core Establishment Vocabularies

TDWG controlled values for recording a taxon's origin and degree of establishment at a place and time.

Generated from: bio/darwin_core_establishment.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class DarwinCoreEstablishmentMeans(RichEnum):
    """
    Describes whether modern human activity accounts for a taxon's presence. Use the case-sensitive string for dwc:establishmentMeans and the expanded meaning IRI for dwciri:establishmentMeans.
    """
    # Enum members
    NATIVE = "native"
    NATIVEREINTRODUCED = "nativeReintroduced"
    INTRODUCED = "introduced"
    INTRODUCEDASSISTEDCOLONISATION = "introducedAssistedColonisation"
    VAGRANT = "vagrant"
    UNCERTAIN = "uncertain"
    NATIVEENDEMIC = "nativeEndemic"

# Set metadata after class creation
DarwinCoreEstablishmentMeans._metadata = {
    "NATIVE": {'description': "The taxon occurs within its natural range, as understood from the area's biogeographic history.", 'meaning': 'dwcem:e001'},
    "NATIVEREINTRODUCED": {'description': 'People returned the taxon to a part of its natural range where it had died out.', 'meaning': 'dwcem:e002'},
    "INTRODUCED": {'description': 'Human activity brought the taxon beyond its natural range, deliberately or inadvertently.', 'meaning': 'dwcem:e003'},
    "INTRODUCEDASSISTEDCOLONISATION": {'description': 'People moved the taxon outside its natural range to establish a self-sustaining wild population.', 'meaning': 'dwcem:e004'},
    "VAGRANT": {'description': 'The taxon occurs temporarily far beyond the area where it normally lives or migrates.', 'meaning': 'dwcem:e005'},
    "UNCERTAIN": {'description': "Available evidence leaves the origin of the taxon's presence in the area unresolved.", 'meaning': 'dwcem:e006'},
    "NATIVEENDEMIC": {'description': "The taxon's entire natural distribution lies within the geographic area in question.", 'meaning': 'dwcem:e007'},
}

class DarwinCoreDegreeOfEstablishment(RichEnum):
    """
    Describes survival, reproduction and spread. Use the case-sensitive string for dwc:degreeOfEstablishment and the expanded meaning IRI for dwciri:degreeOfEstablishment. The blackburn_category annotation gives the corresponding invasion-framework category.
    """
    # Enum members
    NATIVE = "native"
    CAPTIVE = "captive"
    CULTIVATED = "cultivated"
    RELEASED = "released"
    FAILING = "failing"
    CASUAL = "casual"
    REPRODUCING = "reproducing"
    ESTABLISHED = "established"
    COLONISING = "colonising"
    INVASIVE = "invasive"
    WIDESPREADINVASIVE = "widespreadInvasive"

# Set metadata after class creation
DarwinCoreDegreeOfEstablishment._metadata = {
    "NATIVE": {'description': 'The individuals remain within their native range.', 'meaning': 'dwcdoe:d001', 'annotations': {'blackburn_category': 'A'}},
    "CAPTIVE": {'description': 'Individuals are held in captivity or quarantine with measures to prevent escape of individuals or propagules.', 'meaning': 'dwcdoe:d002', 'annotations': {'blackburn_category': 'B1'}},
    "CULTIVATED": {'description': 'Individuals grow under cultivation, with little or no containment to prevent dispersal.', 'meaning': 'dwcdoe:d003', 'annotations': {'blackburn_category': 'B2'}},
    "RELEASED": {'description': 'People have released individuals directly into a new environment.', 'meaning': 'dwcdoe:d004', 'annotations': {'blackburn_category': 'B3'}},
    "FAILING": {'description': 'Released individuals cannot persist for a significant time outside captivity or cultivation.', 'meaning': 'dwcdoe:d005', 'annotations': {'blackburn_category': 'C0'}},
    "CASUAL": {'description': 'Individuals persist outside captivity or cultivation without reproducing.', 'meaning': 'dwcdoe:d006', 'annotations': {'blackburn_category': 'C1'}},
    "REPRODUCING": {'description': 'Individuals reproduce outside captivity or cultivation, but reproduction cannot sustain the population.', 'meaning': 'dwcdoe:d007', 'annotations': {'blackburn_category': 'C2'}},
    "ESTABLISHED": {'description': 'Reproduction sustains the population outside captivity or cultivation at the introduction site.', 'meaning': 'dwcdoe:d008', 'annotations': {'blackburn_category': 'C3'}},
    "COLONISING": {'description': 'The population sustains itself, and individuals survive a significant distance from the introduction site.', 'meaning': 'dwcdoe:d009', 'annotations': {'blackburn_category': 'D1'}},
    "INVASIVE": {'description': 'The population sustains itself, and individuals both survive and reproduce far from the introduction site.', 'meaning': 'dwcdoe:d010', 'annotations': {'blackburn_category': 'D2'}},
    "WIDESPREADINVASIVE": {'description': 'Individuals disperse, survive and reproduce across multiple sites, habitats and regions. Reserve this category for the highest degree of encroachment.', 'meaning': 'dwcdoe:d011', 'annotations': {'blackburn_category': 'E'}},
}

__all__ = [
    "DarwinCoreEstablishmentMeans",
    "DarwinCoreDegreeOfEstablishment",
]