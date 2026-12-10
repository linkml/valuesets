"""
Computational Modeling Software Value Sets

Value sets for widely used software that simulates, analyses, fits or translates computational models, and for the roles such software plays. Each software value carries annotations giving its roles (ModelingSoftwareRole), the modeling frameworks it supports (ModelingFramework), the model formats it reads (ModelEncodingFormat), the simulation experiment formats it accepts (experiment_formats, SimulationExperimentFormat) and the packaging formats it executes (packaging_formats, ModelPackagingFormat), "|"-separated, so that a model description can be checked for consistency. SED-ML and COMBINE/OMEX support is recorded for every tool that ships a BioSimulators image, which executes SED-ML in COMBINE/OMEX archives through the BioSimulators interface even where the tool itself does not read them. PEtab support follows the PEtab project's own software support list (AMICI, pyPESTO, Data2Dynamics; COPASI reaches PEtab only through a separate converter and is not marked). Where a tool is listed in the BioSimulators registry, its registry id is recorded as biosimulators_id and the frameworks and formats follow the registry entry (retrieved 2026-11-21); the registry is the authoritative source for the full list of algorithms each tool implements.

This list is curated, not exhaustive, and will lag behind new tools.

Generated from: computational_modeling/modeling_software.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class ModelingSoftwareRole(RichEnum):
    """
    The role a piece of software plays in a modeling workflow. One tool can play several roles.
    """
    # Enum members
    SIMULATOR = "SIMULATOR"
    ANALYSIS_TOOLKIT = "ANALYSIS_TOOLKIT"
    PARAMETER_INFERENCE = "PARAMETER_INFERENCE"
    FORMAT_TRANSLATOR = "FORMAT_TRANSLATOR"
    MODELING_ENVIRONMENT = "MODELING_ENVIRONMENT"

# Set metadata after class creation
ModelingSoftwareRole._metadata = {
    "SIMULATOR": {'description': 'Runs a model forward or solves for its states (simulation engine).'},
    "ANALYSIS_TOOLKIT": {'description': 'Analyses model structure or behaviour without (only) forward simulation, such as attractor enumeration or flux analysis.'},
    "PARAMETER_INFERENCE": {'description': 'Estimates model parameters, or their distribution, from data.'},
    "FORMAT_TRANSLATOR": {'description': 'Converts models between formats or formalisms.'},
    "MODELING_ENVIRONMENT": {'description': 'Provides an integrated environment for building, editing and running models.'},
}

class ModelingSoftware(RichEnum):
    """
    Widely used software for computational models in biology.
    """
    # Enum members
    TELLURIUM = "TELLURIUM"
    LIBROADRUNNER = "LIBROADRUNNER"
    COPASI = "COPASI"
    VCELL = "VCELL"
    AMICI = "AMICI"
    GILLESPY2 = "GILLESPY2"
    BIONETGEN = "BIONETGEN"
    PYSB = "PYSB"
    KASIM = "KASIM"
    COBRAPY = "COBRAPY"
    COBRA_TOOLBOX = "COBRA_TOOLBOX"
    MABOSS = "MABOSS"
    GINSIM = "GINSIM"
    BIOLQM = "BIOLQM"
    BOOLNET = "BOOLNET"
    BIODIVINE_AEON = "BIODIVINE_AEON"
    PYBOOLNET = "PYBOOLNET"
    CASQ = "CASQ"
    COMPUCELL3D = "COMPUCELL3D"
    MORPHEUS = "MORPHEUS"
    PHYSICELL = "PHYSICELL"
    CHASTE = "CHASTE"
    NETLOGO = "NETLOGO"
    MESA = "MESA"
    SMOLDYN = "SMOLDYN"
    MCELL = "MCELL"
    MAUD = "MAUD"
    PYPESTO = "PYPESTO"
    DATA2DYNAMICS = "DATA2DYNAMICS"

# Set metadata after class creation
ModelingSoftware._metadata = {
    "TELLURIUM": {'description': 'Python environment for reaction-network models, built on libRoadRunner and Antimony.', 'annotations': {'biosimulators_id': 'tellurium', 'roles': 'SIMULATOR|MODELING_ENVIRONMENT', 'frameworks': 'ODE|STOCHASTIC_REACTION_NETWORK', 'formats': 'SBML|ANTIMONY', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "LIBROADRUNNER": {'description': 'High-performance SBML simulation engine for ODE and stochastic simulation.', 'annotations': {'roles': 'SIMULATOR', 'frameworks': 'ODE|STOCHASTIC_REACTION_NETWORK', 'formats': 'SBML'}},
    "COPASI": {'description': 'Environment for simulation and analysis of biochemical networks.', 'annotations': {'biosimulators_id': 'copasi', 'roles': 'SIMULATOR|ANALYSIS_TOOLKIT|PARAMETER_INFERENCE|MODELING_ENVIRONMENT', 'frameworks': 'ODE|STOCHASTIC_REACTION_NETWORK|SDE|HYBRID', 'formats': 'SBML', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "VCELL": {'description': 'Environment for non-spatial and spatial, deterministic and stochastic cell models.', 'annotations': {'biosimulators_id': 'vcell', 'roles': 'SIMULATOR|MODELING_ENVIRONMENT', 'frameworks': 'ODE|PDE|PARTICLE_BASED_SPATIAL|HYBRID', 'formats': 'SBML|VCML', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "AMICI": {'description': 'ODE simulation with forward and adjoint sensitivities, for parameter estimation workflows.', 'annotations': {'biosimulators_id': 'amici', 'roles': 'SIMULATOR', 'frameworks': 'ODE', 'formats': 'SBML', 'experiment_formats': 'PETAB|SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "GILLESPY2": {'description': 'Python package for stochastic and deterministic simulation of reaction networks.', 'annotations': {'biosimulators_id': 'gillespy2', 'roles': 'SIMULATOR', 'frameworks': 'ODE|STOCHASTIC_REACTION_NETWORK', 'formats': 'SBML', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "BIONETGEN": {'description': 'Rule-based modeling with network generation, ODE and stochastic simulation.', 'annotations': {'biosimulators_id': 'bionetgen', 'roles': 'SIMULATOR|MODELING_ENVIRONMENT', 'frameworks': 'ODE|STOCHASTIC_REACTION_NETWORK', 'formats': 'BNGL', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "PYSB": {'description': 'Python framework for rule-based models, with export to BNGL, Kappa and SBML.', 'annotations': {'biosimulators_id': 'pysb', 'roles': 'MODELING_ENVIRONMENT|FORMAT_TRANSLATOR|SIMULATOR', 'frameworks': 'ODE|STOCHASTIC_REACTION_NETWORK', 'formats': 'PYSB|BNGL|KAPPA|SBML'}},
    "KASIM": {'description': 'Stochastic simulator for Kappa rule-based models.', 'annotations': {'biosimulators_id': 'kasim', 'roles': 'SIMULATOR', 'frameworks': 'STOCHASTIC_REACTION_NETWORK', 'formats': 'KAPPA'}},
    "COBRAPY": {'description': 'Python package for constraint-based reconstruction and analysis.', 'annotations': {'biosimulators_id': 'cobrapy', 'roles': 'ANALYSIS_TOOLKIT', 'frameworks': 'FLUX_BALANCE', 'formats': 'SBML|COBRA_JSON|COBRA_MAT', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "COBRA_TOOLBOX": {'description': 'MATLAB toolbox for constraint-based reconstruction and analysis.', 'annotations': {'biosimulators_id': 'cobratoolbox', 'roles': 'ANALYSIS_TOOLKIT', 'frameworks': 'FLUX_BALANCE|HYBRID', 'formats': 'SBML|COBRA_MAT'}},
    "MABOSS": {'description': 'Continuous-time stochastic simulator for logical models.', 'annotations': {'biosimulators_id': 'maboss', 'roles': 'SIMULATOR', 'frameworks': 'STOCHASTIC_LOGICAL_NETWORK', 'formats': 'MABOSS|SBML'}},
    "GINSIM": {'description': 'Environment for building and analysing logical regulatory graphs.', 'annotations': {'biosimulators_id': 'ginsim', 'roles': 'MODELING_ENVIRONMENT|ANALYSIS_TOOLKIT|SIMULATOR', 'frameworks': 'BOOLEAN_NETWORK|MULTI_VALUED_LOGICAL_NETWORK', 'formats': 'GINML|SBML', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "BIOLQM": {'description': 'Java toolkit for logical model formats and transformations used by GINsim.', 'annotations': {'roles': 'FORMAT_TRANSLATOR|ANALYSIS_TOOLKIT', 'frameworks': 'BOOLEAN_NETWORK|MULTI_VALUED_LOGICAL_NETWORK', 'formats': 'SBML|GINML|BOOLNET'}},
    "BOOLNET": {'description': 'R package for generating, simulating and analysing Boolean networks.', 'annotations': {'biosimulators_id': 'boolnet', 'roles': 'SIMULATOR|ANALYSIS_TOOLKIT', 'frameworks': 'BOOLEAN_NETWORK', 'formats': 'BOOLNET|SBML', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "BIODIVINE_AEON": {'description': 'Symbolic attractor and parameter analysis of asynchronous Boolean networks.', 'annotations': {'roles': 'ANALYSIS_TOOLKIT', 'frameworks': 'BOOLEAN_NETWORK', 'formats': 'AEON|BOOLNET|SBML'}},
    "PYBOOLNET": {'description': 'Python package for Boolean network analysis, including trap spaces and model checking.', 'annotations': {'roles': 'ANALYSIS_TOOLKIT', 'frameworks': 'BOOLEAN_NETWORK', 'formats': 'BOOLNET'}},
    "CASQ": {'description': 'Converts process-description maps (CellDesigner, SBGN) into SBML-qual logical models.', 'annotations': {'roles': 'FORMAT_TRANSLATOR', 'frameworks': 'BOOLEAN_NETWORK', 'formats': 'SBML'}},
    "COMPUCELL3D": {'description': 'Multicellular modeling environment based on the cellular Potts model.', 'annotations': {'roles': 'SIMULATOR|MODELING_ENVIRONMENT', 'frameworks': 'CELLULAR_POTTS|PDE|HYBRID', 'formats': 'CC3D'}},
    "MORPHEUS": {'description': 'Multicellular modeling environment combining cellular Potts, ODE and PDE models.', 'annotations': {'biosimulators_id': 'morpheus', 'roles': 'SIMULATOR|MODELING_ENVIRONMENT', 'frameworks': 'CELLULAR_POTTS|ODE|SDE|PDE|STOCHASTIC_REACTION_NETWORK|HYBRID', 'formats': 'MORPHEUSML|SBML'}},
    "PHYSICELL": {'description': 'Off-lattice, centre-based agent-based framework for multicellular systems.', 'annotations': {'roles': 'SIMULATOR', 'frameworks': 'AGENT_BASED|PDE|HYBRID', 'formats': 'PHYSICELL_XML|MULTICELLDS'}},
    "CHASTE": {'description': 'C++ library for cardiac, multicellular and tissue simulations.', 'annotations': {'roles': 'SIMULATOR', 'frameworks': 'AGENT_BASED|PDE|ODE|HYBRID', 'formats': 'GENERAL_PURPOSE_CODE|CELLML'}},
    "NETLOGO": {'description': 'General-purpose agent-based modeling environment.', 'annotations': {'roles': 'MODELING_ENVIRONMENT|SIMULATOR', 'frameworks': 'AGENT_BASED|CELLULAR_AUTOMATON', 'formats': 'GENERAL_PURPOSE_CODE'}},
    "MESA": {'description': 'Python framework for agent-based modeling.', 'annotations': {'roles': 'MODELING_ENVIRONMENT|SIMULATOR', 'frameworks': 'AGENT_BASED', 'formats': 'GENERAL_PURPOSE_CODE'}},
    "SMOLDYN": {'description': 'Particle-based spatial stochastic simulator.', 'annotations': {'biosimulators_id': 'smoldyn', 'roles': 'SIMULATOR', 'frameworks': 'PARTICLE_BASED_SPATIAL', 'formats': 'SMOLDYN', 'experiment_formats': 'SED_ML', 'packaging_formats': 'COMBINE_OMEX'}},
    "MCELL": {'description': 'Monte Carlo simulator of molecules diffusing and reacting in realistic 3D geometry.', 'annotations': {'biosimulators_id': 'mcell', 'roles': 'SIMULATOR', 'frameworks': 'PARTICLE_BASED_SPATIAL', 'formats': 'BNGL|GENERAL_PURPOSE_CODE'}},
    "MAUD": {'description': 'Bayesian inference of kinetic model parameters from steady-state measurements, using Stan.', 'annotations': {'roles': 'PARAMETER_INFERENCE', 'frameworks': 'ODE', 'formats': 'MAUD_TOML'}},
    "PYPESTO": {'description': 'Python toolbox for parameter estimation, profiling and sampling.', 'annotations': {'roles': 'PARAMETER_INFERENCE', 'frameworks': 'ODE', 'formats': 'SBML', 'experiment_formats': 'PETAB'}},
    "DATA2DYNAMICS": {'description': 'MATLAB framework for parameter estimation and identifiability analysis of ODE models.', 'annotations': {'roles': 'PARAMETER_INFERENCE', 'frameworks': 'ODE', 'formats': 'SBML|GENERAL_PURPOSE_CODE', 'experiment_formats': 'PETAB'}},
}

__all__ = [
    "ModelingSoftwareRole",
    "ModelingSoftware",
]