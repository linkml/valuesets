"""
Simulation and Analysis Method Value Sets

Value sets separating what is done with a computational model (the analysis task) from the algorithm that does it. A genome-scale metabolic model is a FLUX_BALANCE model (ModelingFramework); FLUX_OPTIMIZATION is the task; flux balance analysis is the algorithm. Algorithms are drawn from the Kinetic Simulation Algorithm Ontology (KiSAO): SimulationAlgorithm admits any KiSAO algorithm, and CommonSimulationAlgorithm is a static list of frequently used ones.

Generated from: computational_modeling/simulation_methods.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class ModelAnalysisTask(RichEnum):
    """
    What is done with a computational model, independently of the algorithm used.
    """
    # Enum members
    TIME_COURSE = "TIME_COURSE"
    STEADY_STATE = "STEADY_STATE"
    ATTRACTOR_ANALYSIS = "ATTRACTOR_ANALYSIS"
    PARAMETER_SCAN = "PARAMETER_SCAN"
    SENSITIVITY_ANALYSIS = "SENSITIVITY_ANALYSIS"
    PARAMETER_ESTIMATION = "PARAMETER_ESTIMATION"
    IDENTIFIABILITY_ANALYSIS = "IDENTIFIABILITY_ANALYSIS"
    UNCERTAINTY_QUANTIFICATION = "UNCERTAINTY_QUANTIFICATION"
    BIFURCATION_ANALYSIS = "BIFURCATION_ANALYSIS"
    FLUX_OPTIMIZATION = "FLUX_OPTIMIZATION"
    FLUX_RANGE_ANALYSIS = "FLUX_RANGE_ANALYSIS"
    PERTURBATION_SCREEN = "PERTURBATION_SCREEN"
    MODEL_CHECKING = "MODEL_CHECKING"
    MODEL_REDUCTION = "MODEL_REDUCTION"
    MODEL_COMPARISON = "MODEL_COMPARISON"
    OTHER = "OTHER"

# Set metadata after class creation
ModelAnalysisTask._metadata = {
    "TIME_COURSE": {'description': 'Simulate the state of the model over time from given initial conditions.'},
    "STEADY_STATE": {'description': 'Find steady states or equilibria of the model.'},
    "ATTRACTOR_ANALYSIS": {'description': 'Identify the long-term behaviours of a discrete model (fixed points, cyclic attractors, trap spaces).'},
    "PARAMETER_SCAN": {'description': 'Repeat a simulation over a range or grid of parameter values.'},
    "SENSITIVITY_ANALYSIS": {'description': 'Quantify how outputs depend on parameters or inputs.'},
    "PARAMETER_ESTIMATION": {'description': 'Infer parameter values, or their distribution, from data.'},
    "IDENTIFIABILITY_ANALYSIS": {'description': 'Determine which parameters can be determined from the available data.'},
    "UNCERTAINTY_QUANTIFICATION": {'description': 'Propagate uncertainty in parameters or inputs to outputs.'},
    "BIFURCATION_ANALYSIS": {'description': 'Find parameter values at which the qualitative behaviour changes.'},
    "FLUX_OPTIMIZATION": {'description': 'Find a flux distribution optimal for an objective under constraints.'},
    "FLUX_RANGE_ANALYSIS": {'description': 'Determine the feasible range of each flux under constraints.'},
    "PERTURBATION_SCREEN": {'description': 'Simulate systematic perturbations such as gene knockouts, knockdowns, constitutive activation or drug treatment.'},
    "MODEL_CHECKING": {'description': 'Verify formally whether the model satisfies a stated property.'},
    "MODEL_REDUCTION": {'description': 'Derive a smaller model that preserves selected behaviour.'},
    "MODEL_COMPARISON": {'description': 'Compare a model with another model or with a reference description.'},
    "OTHER": {'description': 'An analysis task not covered by the other values'},
}

class CommonSimulationAlgorithm(RichEnum):
    """
    Frequently used simulation and analysis algorithms, each mapped to its KiSAO term. The annotation "framework" names the ModelingFramework values the algorithm applies to ("|"-separated).
    """
    # Enum members
    CVODE = "CVODE"
    CVODES = "CVODES"
    LSODA = "LSODA"
    IDA = "IDA"
    EULER_FORWARD = "EULER_FORWARD"
    RUNGE_KUTTA_4 = "RUNGE_KUTTA_4"
    GILLESPIE_DIRECT = "GILLESPIE_DIRECT"
    GIBSON_BRUCK_NEXT_REACTION = "GIBSON_BRUCK_NEXT_REACTION"
    TAU_LEAPING = "TAU_LEAPING"
    NETWORK_FREE_SIMULATION = "NETWORK_FREE_SIMULATION"
    SYNCHRONOUS_LOGICAL_UPDATE = "SYNCHRONOUS_LOGICAL_UPDATE"
    ASYNCHRONOUS_LOGICAL_UPDATE = "ASYNCHRONOUS_LOGICAL_UPDATE"
    PROBABILISTIC_LOGICAL_UPDATE = "PROBABILISTIC_LOGICAL_UPDATE"
    LOGICAL_STABLE_STATE_SEARCH = "LOGICAL_STABLE_STATE_SEARCH"
    LOGICAL_TRAP_SPACE_IDENTIFICATION = "LOGICAL_TRAP_SPACE_IDENTIFICATION"
    BOOLEAN_KINETIC_MONTE_CARLO = "BOOLEAN_KINETIC_MONTE_CARLO"
    MULTI_STATE_AGENT_BASED_SIMULATION = "MULTI_STATE_AGENT_BASED_SIMULATION"
    FLUX_BALANCE_ANALYSIS = "FLUX_BALANCE_ANALYSIS"
    PARSIMONIOUS_FLUX_BALANCE_ANALYSIS = "PARSIMONIOUS_FLUX_BALANCE_ANALYSIS"
    FLUX_VARIABILITY_ANALYSIS = "FLUX_VARIABILITY_ANALYSIS"
    MOMA = "MOMA"
    ROOM = "ROOM"
    DYNAMIC_FLUX_BALANCE_ANALYSIS = "DYNAMIC_FLUX_BALANCE_ANALYSIS"

# Set metadata after class creation
CommonSimulationAlgorithm._metadata = {
    "CVODE": {'description': 'Variable-order, variable-step ODE solver from SUNDIALS (BDF or Adams-Moulton).', 'meaning': 'KISAO:0000019', 'annotations': {'framework': 'ODE'}},
    "CVODES": {'description': 'CVODE extended with forward and adjoint sensitivity analysis.', 'meaning': 'KISAO:0000496', 'annotations': {'framework': 'ODE'}},
    "LSODA": {'description': 'Livermore ODE solver with automatic switching between stiff and non-stiff methods.', 'meaning': 'KISAO:0000088', 'annotations': {'framework': 'ODE'}},
    "IDA": {'description': 'Variable-order, variable-step DAE solver from SUNDIALS.', 'meaning': 'KISAO:0000283', 'annotations': {'framework': 'DAE|ODE'}},
    "EULER_FORWARD": {'description': 'Explicit fixed-step forward Euler method.', 'meaning': 'KISAO:0000030', 'annotations': {'framework': 'ODE'}, 'aliases': ['Euler forward method']},
    "RUNGE_KUTTA_4": {'description': 'Explicit fourth-order Runge-Kutta method.', 'meaning': 'KISAO:0000032', 'annotations': {'framework': 'ODE'}, 'aliases': ['explicit fourth-order Runge-Kutta method']},
    "GILLESPIE_DIRECT": {'description': 'Exact stochastic simulation algorithm, direct method.', 'meaning': 'KISAO:0000029', 'annotations': {'framework': 'STOCHASTIC_REACTION_NETWORK'}, 'aliases': ['Gillespie direct algorithm']},
    "GIBSON_BRUCK_NEXT_REACTION": {'description': 'Exact stochastic simulation algorithm using the next reaction method.', 'meaning': 'KISAO:0000027', 'annotations': {'framework': 'STOCHASTIC_REACTION_NETWORK'}, 'aliases': ['Gibson-Bruck next reaction algorithm']},
    "TAU_LEAPING": {'description': 'Approximate accelerated stochastic simulation firing several reactions per step.', 'meaning': 'KISAO:0000039', 'annotations': {'framework': 'STOCHASTIC_REACTION_NETWORK'}, 'aliases': ['tau-leaping method']},
    "NETWORK_FREE_SIMULATION": {'description': 'Stochastic simulation of rule-based models without generating the reaction network (NFsim).', 'meaning': 'KISAO:0000263', 'annotations': {'framework': 'STOCHASTIC_REACTION_NETWORK'}, 'aliases': ['NFSim agent-based simulation method']},
    "SYNCHRONOUS_LOGICAL_UPDATE": {'description': 'Logical model simulation in which all variables are updated at each step.', 'meaning': 'KISAO:0000449', 'annotations': {'framework': 'BOOLEAN_NETWORK|MULTI_VALUED_LOGICAL_NETWORK'}, 'aliases': ['synchronous logical model simulation method']},
    "ASYNCHRONOUS_LOGICAL_UPDATE": {'description': 'Logical model simulation in which one variable is updated at a time, giving branching behaviour.', 'meaning': 'KISAO:0000450', 'annotations': {'framework': 'BOOLEAN_NETWORK|MULTI_VALUED_LOGICAL_NETWORK'}, 'aliases': ['asynchronous logical model simulation method']},
    "PROBABILISTIC_LOGICAL_UPDATE": {'description': 'Logical model simulation with probabilities attached to the updates.', 'meaning': 'KISAO:0000573', 'annotations': {'framework': 'BOOLEAN_NETWORK|MULTI_VALUED_LOGICAL_NETWORK|STOCHASTIC_LOGICAL_NETWORK'}, 'aliases': ['probabilistic logical model simulation method']},
    "LOGICAL_STABLE_STATE_SEARCH": {'description': 'Identification of the stable states (fixed points) of a logical model.', 'meaning': 'KISAO:0000660', 'annotations': {'framework': 'BOOLEAN_NETWORK|MULTI_VALUED_LOGICAL_NETWORK'}, 'aliases': ['logical model stable state search method']},
    "LOGICAL_TRAP_SPACE_IDENTIFICATION": {'description': 'Identification of the trap spaces of a logical model.', 'meaning': 'KISAO:0000661', 'annotations': {'framework': 'BOOLEAN_NETWORK|MULTI_VALUED_LOGICAL_NETWORK'}, 'aliases': ['logical model trap space identification method']},
    "BOOLEAN_KINETIC_MONTE_CARLO": {'description': 'Continuous-time stochastic simulation of logical models, as implemented in MaBoSS.', 'meaning': 'KISAO:0000581', 'annotations': {'framework': 'STOCHASTIC_LOGICAL_NETWORK'}, 'aliases': ['BKMC']},
    "MULTI_STATE_AGENT_BASED_SIMULATION": {'description': 'Agent-based simulation of molecules with multiple states, as used for rule-based models.', 'meaning': 'KISAO:0000017', 'annotations': {'framework': 'STOCHASTIC_REACTION_NETWORK|AGENT_BASED'}, 'aliases': ['multi-state agent-based simulation method']},
    "FLUX_BALANCE_ANALYSIS": {'description': 'Optimisation of an objective over the steady-state flux space.', 'meaning': 'KISAO:0000437', 'annotations': {'framework': 'FLUX_BALANCE'}, 'aliases': ['flux balance analysis']},
    "PARSIMONIOUS_FLUX_BALANCE_ANALYSIS": {'description': 'Flux balance analysis that also minimises total flux.', 'meaning': 'KISAO:0000620', 'annotations': {'framework': 'FLUX_BALANCE'}, 'aliases': ['parsimonius flux balance analysis', 'parsimonious flux balance analysis']},
    "FLUX_VARIABILITY_ANALYSIS": {'description': 'Determination of the minimum and maximum of each flux at (near-)optimal objective.', 'meaning': 'KISAO:0000526', 'annotations': {'framework': 'FLUX_BALANCE'}, 'aliases': ['flux variability analysis']},
    "MOMA": {'description': 'Minimisation of metabolic adjustment (quadratic form) for predicting knockout flux distributions.', 'meaning': 'KISAO:0000576', 'annotations': {'framework': 'FLUX_BALANCE'}, 'aliases': ['quadratic MOMA']},
    "ROOM": {'description': 'Regulatory on/off minimisation of flux changes for predicting knockout flux distributions.', 'meaning': 'KISAO:0000580', 'annotations': {'framework': 'FLUX_BALANCE'}},
    "DYNAMIC_FLUX_BALANCE_ANALYSIS": {'description': 'Flux balance analysis coupled to time-varying extracellular concentrations (static optimisation approach).', 'meaning': 'KISAO:0000500', 'annotations': {'framework': 'FLUX_BALANCE|HYBRID'}, 'aliases': ['SOA-DFBA']},
}

__all__ = [
    "ModelAnalysisTask",
    "CommonSimulationAlgorithm",
]