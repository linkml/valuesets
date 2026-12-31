"""
Computational Model Format Value Sets

Value sets for the formats in which computational models, simulation experiments and modeling projects are written. Format versions (for example SBML Level 3 Version 2) are not separate values and belong in a separate version field. SBML packages are a separate, multivalued enum rather than separate format values. Pathway-knowledge formats that cannot be executed (SBGN-ML, BioPAX, GO-CAM) are out of scope.

Generated from: computational_modeling/model_formats.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class ModelEncodingFormat(RichEnum):
    """
    Formats in which a computational model itself is encoded.
    """
    # Enum members
    SBML = "SBML"
    CELLML = "CELLML"
    NEUROML = "NEUROML"
    BNGL = "BNGL"
    KAPPA = "KAPPA"
    PYSB = "PYSB"
    ANTIMONY = "ANTIMONY"
    VCML = "VCML"
    BOOLNET = "BOOLNET"
    AEON = "AEON"
    GINML = "GINML"
    MABOSS = "MABOSS"
    COBRA_JSON = "COBRA_JSON"
    COBRA_MAT = "COBRA_MAT"
    SMOLDYN = "SMOLDYN"
    MORPHEUSML = "MORPHEUSML"
    PHYSICELL_XML = "PHYSICELL_XML"
    CC3D = "CC3D"
    MULTICELLDS = "MULTICELLDS"
    MAUD_TOML = "MAUD_TOML"
    GENERAL_PURPOSE_CODE = "GENERAL_PURPOSE_CODE"
    OTHER = "OTHER"

# Set metadata after class creation
ModelEncodingFormat._metadata = {
    "SBML": {'description': 'Systems Biology Markup Language, the standard XML format for models of biological processes. Use SbmlPackage to record packages such as qual (logical models) or fbc (constraint-based models).', 'meaning': 'EDAM:format_2585'},
    "CELLML": {'description': 'XML format for mathematical models, widely used for physiology.', 'meaning': 'EDAM:format_3240'},
    "NEUROML": {'description': 'XML format for models of neurons and neuronal networks.', 'meaning': 'EDAM:format_3971'},
    "BNGL": {'description': 'Text format for rule-based models of biochemical systems.', 'meaning': 'EDAM:format_3972'},
    "KAPPA": {'description': 'Rule-based modeling language for site-graph rewriting, used by KaSim.'},
    "PYSB": {'description': 'Rule-based models written as Python programs with the PySB library.'},
    "ANTIMONY": {'description': 'Human-readable text language for reaction-network models that compiles to SBML.'},
    "VCML": {'description': 'Native XML format of the Virtual Cell environment.'},
    "BOOLNET": {'description': 'Text format listing one logical update rule per variable, used by BoolNet, PyBoolNet and biodivine-aeon.'},
    "AEON": {'description': 'Text format for logical models with partially specified rules, used by biodivine-aeon.'},
    "GINML": {'description': 'XML format of GINsim for logical regulatory graphs (zipped as zginml).'},
    "MABOSS": {'description': 'Paired network (bnd) and configuration (cfg) files for MaBoSS stochastic logical models.'},
    "COBRA_JSON": {'description': 'JSON serialisation of constraint-based models used by COBRApy and the BiGG database.'},
    "COBRA_MAT": {'description': 'MATLAB MAT-file structure used by the COBRA Toolbox for constraint-based models.'},
    "SMOLDYN": {'description': 'Text configuration format of the Smoldyn particle-based simulator.'},
    "MORPHEUSML": {'description': 'XML format of the Morpheus multicellular modeling environment.'},
    "PHYSICELL_XML": {'description': 'XML settings and rules files of the PhysiCell agent-based framework.'},
    "CC3D": {'description': 'Project files (CC3DML and Python steppables) of CompuCell3D.'},
    "MULTICELLDS": {'description': 'XML data standard for multicellular simulation configurations and outputs.'},
    "MAUD_TOML": {'description': 'TOML files describing a kinetic model, priors and measurements for Maud.'},
    "GENERAL_PURPOSE_CODE": {'description': 'A model written directly in a general-purpose programming language (Python, MATLAB, Julia, R, C++) without a model exchange format.'},
    "OTHER": {'description': 'A model encoding format not covered by the other values'},
}

class SbmlPackage(RichEnum):
    """
    SBML Level 3 packages. A model using several packages takes several values; CORE stands for SBML Level 3 Core used with no package.
    """
    # Enum members
    CORE = "CORE"
    QUAL = "QUAL"
    FBC = "FBC"
    COMP = "COMP"
    MULTI = "MULTI"
    SPATIAL = "SPATIAL"
    DISTRIB = "DISTRIB"
    GROUPS = "GROUPS"
    LAYOUT = "LAYOUT"
    RENDER = "RENDER"

# Set metadata after class creation
SbmlPackage._metadata = {
    "CORE": {'description': 'SBML Level 3 Core, for reaction-network and equation-based models.'},
    "QUAL": {'description': 'Qualitative models, for logical (Boolean and multi-valued) networks.'},
    "FBC": {'description': 'Flux balance constraints, for constraint-based models and gene-product associations.'},
    "COMP": {'description': 'Hierarchical model composition.'},
    "MULTI": {'description': 'Multistate and multicomponent species, for rule-based models.'},
    "SPATIAL": {'description': 'Spatial processes and geometry.'},
    "DISTRIB": {'description': 'Statistical distributions for parameters and values.'},
    "GROUPS": {'description': 'Grouping of model elements.'},
    "LAYOUT": {'description': 'Diagram layout of model elements.'},
    "RENDER": {'description': 'Rendering style for diagram layouts.'},
}

class SimulationExperimentFormat(RichEnum):
    """
    Formats describing what is done with a model: the simulations, parameter changes, estimation problems and outputs of an experiment.
    """
    # Enum members
    SED_ML = "SED_ML"
    PETAB = "PETAB"
    OTHER = "OTHER"

# Set metadata after class creation
SimulationExperimentFormat._metadata = {
    "SED_ML": {'description': 'Simulation Experiment Description Markup Language.', 'meaning': 'EDAM:format_3685'},
    "PETAB": {'description': 'Tabular format for specifying parameter estimation problems for kinetic models.', 'meaning': 'EDAM:format_4015'},
    "OTHER": {'description': 'A simulation experiment format not covered by the other values'},
}

class ModelPackagingFormat(RichEnum):
    """
    Formats that bundle a model with its experiments, data and metadata.
    """
    # Enum members
    COMBINE_OMEX = "COMBINE_OMEX"
    RO_CRATE = "RO_CRATE"
    OTHER = "OTHER"

# Set metadata after class creation
ModelPackagingFormat._metadata = {
    "COMBINE_OMEX": {'description': 'Zip archive with a manifest bundling models, SED-ML files, data and metadata.', 'meaning': 'EDAM:format_3686', 'aliases': ['COMBINE OMEX']},
    "RO_CRATE": {'description': 'Research Object Crate packaging of files with JSON-LD metadata.'},
    "OTHER": {'description': 'A packaging format not covered by the other values'},
}

__all__ = [
    "ModelEncodingFormat",
    "SbmlPackage",
    "SimulationExperimentFormat",
    "ModelPackagingFormat",
]