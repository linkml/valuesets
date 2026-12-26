"""
Canadian Soil Drainage and Water Table Characteristics

Soil water regime attributes from the Canadian National Soil Database (NSDB) Soil Name Table, version 2.

Generated from: earth_science/canadian_soil_water.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class CanadianSoilDrainageClass(RichEnum):
    """
    Rate at which a soil profile loses water relative to its supply. The Soil Name Table uses different codes for these classes than Soil Landscapes of Canada version 1.0.
    """
    # Enum members
    VR = "VR"
    R = "R"
    W = "W"
    MW = "MW"
    I = "I"
    P = "P"
    VP = "VP"
    _ = "-"

# Set metadata after class creation
CanadianSoilDrainageClass._metadata = {
    "VR": {'description': 'Water drains very rapidly relative to supply. The control section usually stores less than 2.5 cm of available water.'},
    "R": {'description': 'Water drains rapidly. The control section typically stores 2.5 to 4 cm of available water.'},
    "W": {'description': 'Water drains readily. The control section typically stores 4 to 5 cm of available water.'},
    "MW": {'description': 'Restricted permeability, a shallow water table or a low gradient slows drainage. Typical water storage is 5 to 6 cm.'},
    "I": {'description': 'Slow water removal keeps the profile wet for a significant part of the growing season.'},
    "P": {'description': 'The profile stays wet through much of the unfrozen period, often with inputs from groundwater or subsurface flow.'},
    "VP": {'description': 'The water table stays at or on the surface for most of the unfrozen period.'},
    "_": {'description': 'The material, such as rock or ice, has no applicable soil drainage class.'},
}

class CanadianSoilWaterTableClass(RichEnum):
    """
    Presence and timing of a water table at a depth of 100 cm in the soil profile. A present water table can have an unspecified period. The table also assigns separate codes to an absent water table and an inapplicable field.
    """
    # Enum members
    YB = "YB"
    YG = "YG"
    YN = "YN"
    YU = "YU"
    NO = "NO"
    _ = "-"

# Set metadata after class creation
CanadianSoilWaterTableClass._metadata = {
    "YB": {'description': 'The water table is present year-round.'},
    "YG": {'description': 'The water table is present during the growing season.'},
    "YN": {'description': 'The water table is present outside the growing season.'},
    "YU": {'description': 'A water table is present, with its period of occurrence unspecified.'},
    "NO": {'description': 'A water table is absent at this depth throughout the year.'},
    "_": {'description': 'The water table field does not apply to this record.'},
}

__all__ = [
    "CanadianSoilDrainageClass",
    "CanadianSoilWaterTableClass",
]