"""
Computational Model Context Value Sets

Value sets describing what a computational model is about and how it was made, independently of its mathematics: the biological scales it covers, what it is for, whose biology it represents, how it is coupled to data, how its parameters were obtained, and where its structure came from.

Labels such as "multiscale model", "digital twin" or "PBPK model" are deliberately not values here. They are combinations: a multiscale model has several ModelBiologicalScale values; a digital twin is INDIVIDUAL_SPECIFIC with CONTINUOUSLY_ASSIMILATED data coupling; a PBPK model is an ODE model (see ModelingFramework) at ORGANISM scale with a COMPARTMENTAL spatial representation.

Generated from: computational_modeling/model_context.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class ModelBiologicalScale(RichEnum):
    """
    A level of biological organisation represented explicitly in a model. A multiscale model takes several values.
    """
    # Enum members
    MOLECULAR = "MOLECULAR"
    SUBCELLULAR = "SUBCELLULAR"
    CELLULAR = "CELLULAR"
    TISSUE = "TISSUE"
    ORGAN = "ORGAN"
    ORGANISM = "ORGANISM"
    POPULATION = "POPULATION"

# Set metadata after class creation
ModelBiologicalScale._metadata = {
    "MOLECULAR": {'description': 'Individual molecules, molecular structures, or molecular interactions.'},
    "SUBCELLULAR": {'description': 'Pathways, networks, organelles or compartments within a cell, such as a signalling cascade or a metabolic network.'},
    "CELLULAR": {'description': 'Whole cells and their behaviours (growth, division, death, migration).'},
    "TISSUE": {'description': 'Multicellular tissues and their organisation.'},
    "ORGAN": {'description': 'Organs or organ systems.'},
    "ORGANISM": {'description': 'The whole organism, including whole-body physiology and pharmacokinetics.'},
    "POPULATION": {'description': 'Populations of organisms, as in epidemiological or ecological models.'},
}

class ModelPurpose(RichEnum):
    """
    What a model is built to do.
    """
    # Enum members
    MECHANISTIC_EXPLANATION = "MECHANISTIC_EXPLANATION"
    HYPOTHESIS_TESTING = "HYPOTHESIS_TESTING"
    QUANTITATIVE_PREDICTION = "QUANTITATIVE_PREDICTION"
    DESIGN = "DESIGN"
    RISK_ASSESSMENT = "RISK_ASSESSMENT"
    KNOWLEDGE_INTEGRATION = "KNOWLEDGE_INTEGRATION"
    EDUCATION = "EDUCATION"
    OTHER = "OTHER"

# Set metadata after class creation
ModelPurpose._metadata = {
    "MECHANISTIC_EXPLANATION": {'description': 'To explain how an observed behaviour arises from known mechanisms.'},
    "HYPOTHESIS_TESTING": {'description': 'To test whether a hypothesised mechanism can produce an observed behaviour.'},
    "QUANTITATIVE_PREDICTION": {'description': 'To predict quantitative outcomes of new conditions or perturbations.'},
    "DESIGN": {'description': 'To design an intervention, experiment, strain or circuit, as in metabolic engineering or synthetic biology.'},
    "RISK_ASSESSMENT": {'description': 'To estimate hazard, exposure or risk, as in toxicology and regulatory science.'},
    "KNOWLEDGE_INTEGRATION": {'description': 'To integrate curated knowledge into a consistent, checkable form, for example to test whether a pathway description is complete.'},
    "EDUCATION": {'description': 'To teach or illustrate a mechanism.'},
    "OTHER": {'description': 'A purpose not covered by the other values'},
}

class ModelSubjectSpecificity(RichEnum):
    """
    Whose biology a model represents.
    """
    # Enum members
    GENERIC = "GENERIC"
    CONTEXT_SPECIFIC = "CONTEXT_SPECIFIC"
    POPULATION_TYPICAL = "POPULATION_TYPICAL"
    VIRTUAL_POPULATION = "VIRTUAL_POPULATION"
    INDIVIDUAL_SPECIFIC = "INDIVIDUAL_SPECIFIC"

# Set metadata after class creation
ModelSubjectSpecificity._metadata = {
    "GENERIC": {'description': 'A generic mechanism not tied to a particular organism, cell type or individual.'},
    "CONTEXT_SPECIFIC": {'description': 'A particular organism, strain, cell type or tissue, such as a cell-type-specific metabolic model.'},
    "POPULATION_TYPICAL": {'description': 'A typical or average member of a population.'},
    "VIRTUAL_POPULATION": {'description': 'A set of parameterisations representing the variability of a population (a virtual cohort).'},
    "INDIVIDUAL_SPECIFIC": {'description': 'A particular individual patient, organism or culture.'},
}

class ModelDataCoupling(RichEnum):
    """
    How a model is coupled to data from the system it represents over time.
    """
    # Enum members
    STATIC = "STATIC"
    PERIODICALLY_RECALIBRATED = "PERIODICALLY_RECALIBRATED"
    CONTINUOUSLY_ASSIMILATED = "CONTINUOUSLY_ASSIMILATED"

# Set metadata after class creation
ModelDataCoupling._metadata = {
    "STATIC": {'description': 'The model is built or calibrated once and then used without updating.'},
    "PERIODICALLY_RECALIBRATED": {'description': 'The model is recalibrated against new data at intervals.'},
    "CONTINUOUSLY_ASSIMILATED": {'description': "The model's state or parameters are updated as data from the represented system arrive, as in a digital twin."},
}

class ModelParameterizationStatus(RichEnum):
    """
    How the parameters of a model were obtained.
    """
    # Enum members
    NOT_APPLICABLE = "NOT_APPLICABLE"
    STRUCTURE_ONLY = "STRUCTURE_ONLY"
    SAMPLED_UNCALIBRATED = "SAMPLED_UNCALIBRATED"
    LITERATURE_VALUES = "LITERATURE_VALUES"
    FITTED_POINT_ESTIMATE = "FITTED_POINT_ESTIMATE"
    POSTERIOR_DISTRIBUTION = "POSTERIOR_DISTRIBUTION"

# Set metadata after class creation
ModelParameterizationStatus._metadata = {
    "NOT_APPLICABLE": {'description': 'The formalism has no numerical parameters, as in a Boolean network.'},
    "STRUCTURE_ONLY": {'description': 'The structure is specified but parameters are not, so only behaviour that holds for any parameter values can be analysed.'},
    "SAMPLED_UNCALIBRATED": {'description': 'Parameters are sampled from broad ranges to study behaviour across parameter space, without calibration to data.'},
    "LITERATURE_VALUES": {'description': 'Parameters are taken from published measurements or earlier models.'},
    "FITTED_POINT_ESTIMATE": {'description': 'Parameters are fitted to data as a single best estimate.'},
    "POSTERIOR_DISTRIBUTION": {'description': 'Parameters are represented as a probability distribution inferred from data, as in Bayesian kinetic model inference.'},
}

class ModelDerivation(RichEnum):
    """
    Where the structure of a model came from.
    """
    # Enum members
    HAND_AUTHORED = "HAND_AUTHORED"
    GENERATED_FROM_KNOWLEDGE_BASE = "GENERATED_FROM_KNOWLEDGE_BASE"
    RECONSTRUCTED_FROM_GENOME = "RECONSTRUCTED_FROM_GENOME"
    INFERRED_FROM_DATA = "INFERRED_FROM_DATA"
    REDUCED_FROM_MODEL = "REDUCED_FROM_MODEL"
    COMPOSED_FROM_MODELS = "COMPOSED_FROM_MODELS"
    OTHER = "OTHER"

# Set metadata after class creation
ModelDerivation._metadata = {
    "HAND_AUTHORED": {'description': 'Written by a modeller from the literature and expert knowledge.'},
    "GENERATED_FROM_KNOWLEDGE_BASE": {'description': 'Generated mechanically from a curated knowledge resource, such as a pathway database, a signed-interaction resource, or a causal activity model, by a fixed translation rule.'},
    "RECONSTRUCTED_FROM_GENOME": {'description': 'Reconstructed from genome annotation, as for draft genome-scale metabolic models.'},
    "INFERRED_FROM_DATA": {'description': 'Structure inferred from experimental data, as in network inference.'},
    "REDUCED_FROM_MODEL": {'description': 'Obtained by reducing, extracting from or approximating another model.'},
    "COMPOSED_FROM_MODELS": {'description': 'Assembled by combining existing models.'},
    "OTHER": {'description': 'A derivation not covered by the other values'},
}

__all__ = [
    "ModelBiologicalScale",
    "ModelPurpose",
    "ModelSubjectSpecificity",
    "ModelDataCoupling",
    "ModelParameterizationStatus",
    "ModelDerivation",
]