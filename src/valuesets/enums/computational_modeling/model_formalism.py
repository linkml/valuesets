"""
Computational Model Formalism Value Sets

Value sets describing the mathematical formalism of a computational model, split into independent axes: the overall paradigm, the type of state variables, how time, chance and space are represented, what a single variable stands for, and how the model is written down. A model is described by choosing one value on each axis that applies to it; axes that do not apply (for example time representation for a statistical model) are left unset.

The axes follow the dimensions of the Systems Biology Ontology "modelling framework" branch (SBO:0000004), which pre-composes continuous/discrete, spatial/non-spatial and deterministic/stochastic. ModelingFramework provides named combinations of the axes for convenience; each of its values records its axis values as annotations, and those annotations are tested against the axis enums so the shorthand cannot drift from its definition.

Generated from: computational_modeling/model_formalism.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class ModelingParadigm(RichEnum):
    """
    The top-level kind of computational model: a mechanistic model whose state evolves according to rules or equations, a mechanistic model that only bounds the admissible states, or a statistical model learned from data.
    """
    # Enum members
    MECHANISTIC_DYNAMICAL = "MECHANISTIC_DYNAMICAL"
    MECHANISTIC_CONSTRAINT_BASED = "MECHANISTIC_CONSTRAINT_BASED"
    STATISTICAL_LEARNED = "STATISTICAL_LEARNED"
    OTHER = "OTHER"

# Set metadata after class creation
ModelingParadigm._metadata = {
    "MECHANISTIC_DYNAMICAL": {'description': 'A mechanistic model whose state changes according to explicit rules or equations (differential equations, reaction kinetics, logical update rules, agent rules).'},
    "MECHANISTIC_CONSTRAINT_BASED": {'description': 'A mechanistic model that captures bounds on the possible behaviour of a system, typically at steady state, which may be further reduced by an objective function. Includes genome-scale metabolic models.'},
    "STATISTICAL_LEARNED": {'description': 'A model whose input-output mapping is learned from data rather than derived from mechanism, such as QSAR and machine-learning models.'},
    "OTHER": {'description': 'A paradigm not covered by the other values'},
}

class ModelStateVariableType(RichEnum):
    """
    The type of values that the state variables of a model can take.
    """
    # Enum members
    CONTINUOUS = "CONTINUOUS"
    DISCRETE_COUNT = "DISCRETE_COUNT"
    BOOLEAN = "BOOLEAN"
    MULTI_VALUED = "MULTI_VALUED"
    FUZZY = "FUZZY"
    MIXED = "MIXED"

# Set metadata after class creation
ModelStateVariableType._metadata = {
    "CONTINUOUS": {'description': 'State variables are real-valued quantities such as concentrations, amounts or fluxes.'},
    "DISCRETE_COUNT": {'description': 'State variables are integer counts, such as numbers of molecules.'},
    "BOOLEAN": {'description': 'State variables take one of two values (on/off, active/inactive).'},
    "MULTI_VALUED": {'description': 'State variables take one of a small, defined number of ordered levels.'},
    "FUZZY": {'description': 'State variables take intermediate or undetermined logical values.'},
    "MIXED": {'description': 'Different state variables are of different types, as in a hybrid model with both continuous and discrete variables.'},
}

class ModelTimeRepresentation(RichEnum):
    """
    How a model represents time.
    """
    # Enum members
    CONTINUOUS_TIME = "CONTINUOUS_TIME"
    DISCRETE_TIME = "DISCRETE_TIME"
    NONE = "NONE"

# Set metadata after class creation
ModelTimeRepresentation._metadata = {
    "CONTINUOUS_TIME": {'description': 'Time is a real-valued variable; the state changes continuously or at events placed anywhere on the time line.'},
    "DISCRETE_TIME": {'description': 'Time advances in discrete steps or updates, as in a logical network or a cellular automaton.'},
    "NONE": {'description': 'The model has no explicit time; it describes a steady state, an equilibrium, or a static input-output mapping.'},
}

class ModelStochasticity(RichEnum):
    """
    Whether a model's behaviour from a given state is fully determined, branches without assigned probabilities, or branches with assigned probabilities.
    """
    # Enum members
    DETERMINISTIC = "DETERMINISTIC"
    NONDETERMINISTIC = "NONDETERMINISTIC"
    STOCHASTIC = "STOCHASTIC"

# Set metadata after class creation
ModelStochasticity._metadata = {
    "DETERMINISTIC": {'description': 'The same initial state always produces the same behaviour.'},
    "NONDETERMINISTIC": {'description': 'A state can have several possible successors, with no probabilities attached, as in the asynchronous updating of a logical network. The analysis concerns which behaviours are possible.'},
    "STOCHASTIC": {'description': 'A state can have several possible successors, each with an assigned probability or rate, as in a stochastic reaction network or a stochastic differential equation.'},
}

class ModelSpatialRepresentation(RichEnum):
    """
    How a model represents space.
    """
    # Enum members
    NON_SPATIAL = "NON_SPATIAL"
    COMPARTMENTAL = "COMPARTMENTAL"
    CONTINUUM = "CONTINUUM"
    LATTICE = "LATTICE"
    OFF_LATTICE = "OFF_LATTICE"

# Set metadata after class creation
ModelSpatialRepresentation._metadata = {
    "NON_SPATIAL": {'description': 'The system is treated as a single well-mixed volume, or space is irrelevant.'},
    "COMPARTMENTAL": {'description': 'The system is divided into several well-mixed compartments (organelles, organs, tissues) with exchange between them, but no geometry inside each compartment.'},
    "CONTINUUM": {'description': 'Quantities are fields defined over continuous space, typically described by partial differential equations.'},
    "LATTICE": {'description': 'Space is a discrete grid, as in cellular automata and cellular Potts models.'},
    "OFF_LATTICE": {'description': 'Entities have positions in continuous space without a grid, as in centre-based cell models and particle-based molecular simulation.'},
}

class ModelEntityResolution(RichEnum):
    """
    What a single model variable or agent stands for: an aggregate quantity for a population of identical entities, or an individual entity. This is the axis that distinguishes an agent-based model from a population model independently of how space is represented.
    """
    # Enum members
    POPULATION_AGGREGATE = "POPULATION_AGGREGATE"
    INDIVIDUAL_PARTICLE = "INDIVIDUAL_PARTICLE"
    INDIVIDUAL_AGENT = "INDIVIDUAL_AGENT"

# Set metadata after class creation
ModelEntityResolution._metadata = {
    "POPULATION_AGGREGATE": {'description': 'A variable is the amount, concentration or activity of a whole population of entities of one type (a molecular species, a cell type).'},
    "INDIVIDUAL_PARTICLE": {'description': 'Each simulated element is an individual molecule or particle with little internal state.'},
    "INDIVIDUAL_AGENT": {'description': 'Each simulated element is an individual agent (a cell, an organism, a vesicle) with its own internal state and behavioural rules.'},
}

class ModelSpecificationStyle(RichEnum):
    """
    How a model is authored, independently of the formalism it is simulated in. A rule-based model, for example, can be expanded into ordinary differential equations or simulated stochastically without network generation.
    """
    # Enum members
    REACTION_NETWORK = "REACTION_NETWORK"
    RULE_BASED = "RULE_BASED"
    EXPLICIT_EQUATIONS = "EXPLICIT_EQUATIONS"
    LOGICAL_RULES = "LOGICAL_RULES"
    AGENT_RULES = "AGENT_RULES"
    LEARNED_FUNCTION = "LEARNED_FUNCTION"
    OTHER = "OTHER"

# Set metadata after class creation
ModelSpecificationStyle._metadata = {
    "REACTION_NETWORK": {'description': 'An explicit list of species and reactions with rate laws or stoichiometry.'},
    "RULE_BASED": {'description': 'Rules over molecular sites and states from which the set of species and reactions is generated or simulated implicitly.'},
    "EXPLICIT_EQUATIONS": {'description': 'Mathematical equations written directly, rather than generated from reactions.'},
    "LOGICAL_RULES": {'description': 'An update rule (a logical function of regulators) for each variable.'},
    "AGENT_RULES": {'description': 'Behavioural rules for individual agents and their interactions.'},
    "LEARNED_FUNCTION": {'description': 'A function fitted to data, such as a regression model or neural network.'},
    "OTHER": {'description': 'A specification style not covered by the other values'},
}

class ModelingFramework(RichEnum):
    """
    Named modeling frameworks, as shorthand for common combinations of the formalism axes. Each value records its axis values as annotations (paradigm, state_variable_type, time_representation, stochasticity, spatial_representation, entity_resolution); where an axis admits several values they are separated by "|". Use the axis enums directly when a model does not fit a named framework.
    """
    # Enum members
    ODE = "ODE"
    DAE = "DAE"
    DDE = "DDE"
    SDE = "SDE"
    PDE = "PDE"
    STOCHASTIC_REACTION_NETWORK = "STOCHASTIC_REACTION_NETWORK"
    SPATIAL_STOCHASTIC_REACTION_NETWORK = "SPATIAL_STOCHASTIC_REACTION_NETWORK"
    PARTICLE_BASED_SPATIAL = "PARTICLE_BASED_SPATIAL"
    BOOLEAN_NETWORK = "BOOLEAN_NETWORK"
    MULTI_VALUED_LOGICAL_NETWORK = "MULTI_VALUED_LOGICAL_NETWORK"
    STOCHASTIC_LOGICAL_NETWORK = "STOCHASTIC_LOGICAL_NETWORK"
    PETRI_NET = "PETRI_NET"
    FLUX_BALANCE = "FLUX_BALANCE"
    AGENT_BASED = "AGENT_BASED"
    CELLULAR_POTTS = "CELLULAR_POTTS"
    CELLULAR_AUTOMATON = "CELLULAR_AUTOMATON"
    STATISTICAL_MODEL = "STATISTICAL_MODEL"
    HYBRID = "HYBRID"

# Set metadata after class creation
ModelingFramework._metadata = {
    "ODE": {'description': 'Deterministic continuous model of well-mixed quantities, described by ordinary differential equations. Includes most kinetic models of biochemical networks and physiologically-based pharmacokinetic models.', 'meaning': 'SBO:0000675', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'CONTINUOUS', 'time_representation': 'CONTINUOUS_TIME', 'stochasticity': 'DETERMINISTIC', 'spatial_representation': 'NON_SPATIAL|COMPARTMENTAL', 'entity_resolution': 'POPULATION_AGGREGATE'}, 'aliases': ['deterministic non-spatial continuous framework']},
    "DAE": {'description': 'Deterministic continuous model combining differential equations with algebraic constraints.', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'CONTINUOUS', 'time_representation': 'CONTINUOUS_TIME', 'stochasticity': 'DETERMINISTIC', 'spatial_representation': 'NON_SPATIAL|COMPARTMENTAL', 'entity_resolution': 'POPULATION_AGGREGATE'}},
    "DDE": {'description': 'Deterministic continuous model in which rates depend on the state at earlier times.', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'CONTINUOUS', 'time_representation': 'CONTINUOUS_TIME', 'stochasticity': 'DETERMINISTIC', 'spatial_representation': 'NON_SPATIAL|COMPARTMENTAL', 'entity_resolution': 'POPULATION_AGGREGATE'}},
    "SDE": {'description': 'Continuous model of well-mixed quantities with stochastic terms, such as the chemical Langevin equation.', 'meaning': 'SBO:0000676', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'CONTINUOUS', 'time_representation': 'CONTINUOUS_TIME', 'stochasticity': 'STOCHASTIC', 'spatial_representation': 'NON_SPATIAL|COMPARTMENTAL', 'entity_resolution': 'POPULATION_AGGREGATE'}, 'aliases': ['stochastic non-spatial continuous framework']},
    "PDE": {'description': 'Continuous model of quantities distributed over space, such as a reaction-diffusion system.', 'meaning': 'SBO:0000292', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'CONTINUOUS', 'time_representation': 'CONTINUOUS_TIME|NONE', 'stochasticity': 'DETERMINISTIC', 'spatial_representation': 'CONTINUUM', 'entity_resolution': 'POPULATION_AGGREGATE'}, 'aliases': ['spatial continuous framework']},
    "STOCHASTIC_REACTION_NETWORK": {'description': 'Discrete stochastic model of molecule counts in a well-mixed volume, governed by the chemical master equation and typically simulated with the Gillespie algorithm or its approximations.', 'meaning': 'SBO:0000679', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'DISCRETE_COUNT', 'time_representation': 'CONTINUOUS_TIME', 'stochasticity': 'STOCHASTIC', 'spatial_representation': 'NON_SPATIAL|COMPARTMENTAL', 'entity_resolution': 'POPULATION_AGGREGATE'}, 'aliases': ['population-based discrete non-spatial simulation']},
    "SPATIAL_STOCHASTIC_REACTION_NETWORK": {'description': 'Discrete stochastic model tracking molecule counts in each subvolume of a spatial mesh (reaction-diffusion master equation).', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'DISCRETE_COUNT', 'time_representation': 'CONTINUOUS_TIME', 'stochasticity': 'STOCHASTIC', 'spatial_representation': 'LATTICE', 'entity_resolution': 'POPULATION_AGGREGATE'}},
    "PARTICLE_BASED_SPATIAL": {'description': 'Model tracking individual molecules or particles moving in space, for example by Brownian dynamics.', 'meaning': 'SBO:0000678', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'CONTINUOUS', 'time_representation': 'CONTINUOUS_TIME|DISCRETE_TIME', 'stochasticity': 'STOCHASTIC', 'spatial_representation': 'OFF_LATTICE', 'entity_resolution': 'INDIVIDUAL_PARTICLE'}, 'aliases': ['particle-based discrete spatial simulation']},
    "BOOLEAN_NETWORK": {'description': 'Logical model in which each variable is on or off and is updated by a Boolean function of its regulators.', 'meaning': 'SBO:0000547', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'BOOLEAN', 'time_representation': 'DISCRETE_TIME', 'stochasticity': 'DETERMINISTIC|NONDETERMINISTIC', 'spatial_representation': 'NON_SPATIAL', 'entity_resolution': 'POPULATION_AGGREGATE'}, 'aliases': ['boolean logical framework']},
    "MULTI_VALUED_LOGICAL_NETWORK": {'description': 'Logical model in which variables take one of several discrete levels, as in the Thomas formalism.', 'meaning': 'SBO:0000548', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'MULTI_VALUED', 'time_representation': 'DISCRETE_TIME', 'stochasticity': 'DETERMINISTIC|NONDETERMINISTIC', 'spatial_representation': 'NON_SPATIAL', 'entity_resolution': 'POPULATION_AGGREGATE'}, 'aliases': ['multi-valued logical framework']},
    "STOCHASTIC_LOGICAL_NETWORK": {'description': 'Logical model with transition rates or probabilities attached to the update of each variable, simulated in continuous time as in MaBoSS.', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'BOOLEAN|MULTI_VALUED', 'time_representation': 'CONTINUOUS_TIME|DISCRETE_TIME', 'stochasticity': 'STOCHASTIC', 'spatial_representation': 'NON_SPATIAL', 'entity_resolution': 'POPULATION_AGGREGATE'}},
    "PETRI_NET": {'description': 'Bipartite graph of places and transitions with tokens; includes the discrete, stochastic and continuous Petri net variants.', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'DISCRETE_COUNT|CONTINUOUS', 'time_representation': 'DISCRETE_TIME|CONTINUOUS_TIME', 'stochasticity': 'DETERMINISTIC|NONDETERMINISTIC|STOCHASTIC', 'spatial_representation': 'NON_SPATIAL', 'entity_resolution': 'POPULATION_AGGREGATE'}},
    "FLUX_BALANCE": {'description': 'Steady-state model of reaction fluxes constrained by stoichiometry and flux bounds, typically optimised for an objective. Genome-scale metabolic models are models of this kind; flux balance analysis is an algorithm applied to them (see SimulationAlgorithm).', 'meaning': 'SBO:0000624', 'annotations': {'paradigm': 'MECHANISTIC_CONSTRAINT_BASED', 'state_variable_type': 'CONTINUOUS', 'time_representation': 'NONE', 'stochasticity': 'DETERMINISTIC', 'spatial_representation': 'NON_SPATIAL|COMPARTMENTAL', 'entity_resolution': 'POPULATION_AGGREGATE'}, 'aliases': ['flux balance framework']},
    "AGENT_BASED": {'description': 'Model of individual agents with internal state and behavioural rules, with or without explicit space.', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'MIXED|DISCRETE_COUNT|CONTINUOUS', 'time_representation': 'DISCRETE_TIME|CONTINUOUS_TIME', 'stochasticity': 'DETERMINISTIC|STOCHASTIC', 'spatial_representation': 'NON_SPATIAL|COMPARTMENTAL|LATTICE|OFF_LATTICE', 'entity_resolution': 'INDIVIDUAL_AGENT'}},
    "CELLULAR_POTTS": {'description': 'Lattice-based multicellular model in which each cell occupies a set of lattice sites and moves by energy-minimising stochastic updates.', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'MIXED', 'time_representation': 'DISCRETE_TIME', 'stochasticity': 'STOCHASTIC', 'spatial_representation': 'LATTICE', 'entity_resolution': 'INDIVIDUAL_AGENT'}},
    "CELLULAR_AUTOMATON": {'description': 'Lattice of cells, each with a discrete state updated by a rule over its neighbours.', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL', 'state_variable_type': 'BOOLEAN|MULTI_VALUED', 'time_representation': 'DISCRETE_TIME', 'stochasticity': 'DETERMINISTIC|STOCHASTIC', 'spatial_representation': 'LATTICE', 'entity_resolution': 'POPULATION_AGGREGATE'}},
    "STATISTICAL_MODEL": {'description': 'Model learned from data, such as a QSAR regression, a classifier or a neural network.', 'annotations': {'paradigm': 'STATISTICAL_LEARNED'}},
    "HYBRID": {'description': 'Model combining several of the frameworks above, for example an agent-based model with an intracellular logical network in each agent, or flux balance coupled to ordinary differential equations. Describe each component with its own framework where possible.', 'meaning': 'SBO:0000681', 'annotations': {'paradigm': 'MECHANISTIC_DYNAMICAL|MECHANISTIC_CONSTRAINT_BASED'}, 'aliases': ['hybrid framework']},
}

__all__ = [
    "ModelingParadigm",
    "ModelStateVariableType",
    "ModelTimeRepresentation",
    "ModelStochasticity",
    "ModelSpatialRepresentation",
    "ModelEntityResolution",
    "ModelSpecificationStyle",
    "ModelingFramework",
]