"""
Respiratory Particle Dosimetry

Descriptive metadata for respiratory particle dosimetry reports from Applied Research Associates' Multiple-Path Particle Dosimetry (MPPD) model v3.04. The permissible value identifiers are locally curated.

Generated from: environmental_health/respiratory_dosimetry.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class RespiratoryDosimetryReportingLevelEnum(RichEnum):
    """
    Grouping of a reported respiratory deposition or dosimetry measurement.
    """
    # Enum members
    INDIVIDUAL = "INDIVIDUAL"
    LOBE = "LOBE"
    RESPIRATORY_REGION = "RESPIRATORY_REGION"
    AIRWAY_GENERATION = "AIRWAY_GENERATION"
    INDIVIDUAL_AIRWAY = "INDIVIDUAL_AIRWAY"

# Set metadata after class creation
RespiratoryDosimetryReportingLevelEnum._metadata = {
    "INDIVIDUAL": {'description': 'One result for the modeled individual as a whole.'},
    "LOBE": {'description': 'A separate result for each lung lobe.'},
    "RESPIRATORY_REGION": {'description': 'A separate result for each region of the respiratory tract.'},
    "AIRWAY_GENERATION": {'description': 'A result grouped by branching generation of the airway tree.'},
    "INDIVIDUAL_AIRWAY": {'description': 'A separate result for each individual airway.'},
}

class InhalationRouteDetailEnum(RichEnum):
    """
    Route by which inhaled air enters the respiratory tract.
    """
    # Enum members
    NASAL = "NASAL"
    ORAL = "ORAL"
    ORONASAL = "ORONASAL"
    ENDOTRACHEAL = "ENDOTRACHEAL"

# Set metadata after class creation
InhalationRouteDetailEnum._metadata = {
    "NASAL": {'description': 'Inhaled air enters through the nose only.'},
    "ORAL": {'description': 'Inhaled air enters through the mouth only.'},
    "ORONASAL": {'description': 'Inhaled air enters through both the nose and the mouth.'},
    "ENDOTRACHEAL": {'description': 'Inhaled air enters the trachea through an endotracheal tube.'},
}

class AirwayPathModelTypeEnum(RichEnum):
    """
    How the model represents airway paths when calculating particle deposition.
    """
    # Enum members
    SINGLE_PATH = "SINGLE_PATH"
    MULTIPLE_PATH = "MULTIPLE_PATH"

# Set metadata after class creation
AirwayPathModelTypeEnum._metadata = {
    "SINGLE_PATH": {'description': 'Represents each airway generation by a typical path for the deposition calculation.'},
    "MULTIPLE_PATH": {'description': 'Calculates deposition separately for every airway in the modeled lung.'},
}

__all__ = [
    "RespiratoryDosimetryReportingLevelEnum",
    "InhalationRouteDetailEnum",
    "AirwayPathModelTypeEnum",
]