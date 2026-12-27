"""
Data Use Conditions and Research Purposes

Dataset permissions and conditions from GA4GH DUO, and research purposes from DUO and HL7.

Generated from: data/data_use.yaml
"""

from __future__ import annotations

from valuesets.generators.rich_enum import RichEnum

class DataUsePermissionEnum(RichEnum):
    """
    Primary data use permissions from the GA4GH Data Use Ontology (DUO) indicating what research purposes data can be used for.
    """
    # Enum members
    GRU = "GRU"
    HMB = "HMB"
    DS = "DS"
    NRES = "NRES"
    POA = "POA"
    NO_RESTRICTION = "NO_RESTRICTION"

# Set metadata after class creation
DataUsePermissionEnum._metadata = {
    "GRU": {'description': 'General research use - allowed for any research purpose including health/medical/biomedical, fundamental biology, population origins, statistical methods development, and social-sciences research.', 'meaning': 'DUO:0000042', 'aliases': ['general research use']},
    "HMB": {'description': 'Health/medical/biomedical research only - does not include study of population origins or ancestry.', 'meaning': 'DUO:0000006', 'aliases': ['health or medical or biomedical research']},
    "DS": {'description': 'Disease-specific research - use allowed only for research related to specified disease(s). Should be coupled with disease ontology term.', 'meaning': 'DUO:0000007', 'aliases': ['disease specific research']},
    "NRES": {'description': 'This data use permission indicates there is no restriction on use.', 'meaning': 'DUO:0000004'},
    "POA": {'description': 'This data use permission indicates that use of the data is limited to the study of population origins or ancestry.', 'meaning': 'DUO:0000011'},
    "NO_RESTRICTION": {'description': 'No restriction on use of the data.', 'meaning': 'DUO:0000004', 'aliases': ['no restriction'], 'deprecated': 'Use data_use_permission NRES.'},
}

class DataUseModifierEnum(RichEnum):
    """
    Additional conditions and modifiers for data use from the GA4GH Data Use Ontology (DUO).
    """
    # Enum members
    NPUNCU = "NPUNCU"
    NCU = "NCU"
    IRB = "IRB"
    NRES = "NRES"
    NMDS = "NMDS"
    RS = "RS"
    PUB = "PUB"
    US = "US"
    NPOA = "NPOA"
    COL = "COL"
    TS = "TS"
    NPU = "NPU"
    MOR = "MOR"
    GSO = "GSO"
    RTN = "RTN"
    CC = "CC"
    IS = "IS"
    GS = "GS"
    PS = "PS"
    NPO = "NPO"

# Set metadata after class creation
DataUseModifierEnum._metadata = {
    "NPUNCU": {'description': 'Not-for-profit use only - use limited to not-for-profit organizations and non-commercial use.', 'meaning': 'DUO:0000018', 'aliases': ['not for profit, non commercial use only']},
    "NCU": {'description': 'Non-commercial use only - data can be used by commercial organizations for research but not commercial purposes.', 'meaning': 'DUO:0000046', 'aliases': ['non-commercial use only']},
    "IRB": {'description': 'Ethics approval required - requestor must provide documentation of local IRB/ERB approval.', 'meaning': 'DUO:0000021', 'aliases': ['ethics approval required']},
    "NRES": {'description': 'No restriction on data use.', 'meaning': 'DUO:0000004', 'aliases': ['no restriction'], 'deprecated': 'Move to data_use_permission NRES after reconciling any existing permission.'},
    "NMDS": {'description': 'No general methods research - does not allow methods development.', 'meaning': 'DUO:0000015', 'aliases': ['no general methods research']},
    "RS": {'description': 'Research-specific restrictions apply.', 'meaning': 'DUO:0000012', 'aliases': ['research specific restrictions']},
    "PUB": {'description': 'This data use modifier indicates that requestor agrees to make results of studies using the data available to the larger scientific community.', 'meaning': 'DUO:0000019'},
    "US": {'description': 'This data use modifier indicates that use is limited to use by approved users.', 'meaning': 'DUO:0000026'},
    "NPOA": {'description': 'This data use modifier indicates use for purposes of population, origin, or ancestry research is prohibited.', 'meaning': 'DUO:00000044'},
    "COL": {'description': 'This data use modifier indicates that the requestor must agree to collaboration with the primary study investigator(s).', 'meaning': 'DUO:0000020'},
    "TS": {'description': 'This data use modifier indicates that use is approved for a specific number of months.', 'meaning': 'DUO:0000025'},
    "NPU": {'description': 'This data use modifier indicates that use of the data is limited to not-for-profit organizations.', 'meaning': 'DUO:0000045'},
    "MOR": {'description': 'This data use modifier indicates that requestor agrees not to publish results of studies until a specific date.', 'meaning': 'DUO:0000024'},
    "GSO": {'description': 'This data use modifier indicates that use is limited to genetic studies only (i.e., studies that include genotype research alone or both genotype and phenotype research, but not phenotype research exclusively)', 'meaning': 'DUO:0000016'},
    "RTN": {'description': 'This data use modifier indicates that the requestor must return derived/enriched data to the database/resource.', 'meaning': 'DUO:0000029'},
    "CC": {'description': 'This data use modifier indicates that use is allowed for clinical use and care.', 'meaning': 'DUO:0000043'},
    "IS": {'description': 'This data use modifier indicates that use is limited to use within an approved institution.', 'meaning': 'DUO:0000028'},
    "GS": {'description': 'This data use modifier indicates that use is limited to within a specific geographic region.', 'meaning': 'DUO:0000022'},
    "PS": {'description': 'This data use modifier indicates that use is limited to use within an approved project.', 'meaning': 'DUO:0000027'},
    "NPO": {'description': 'Use limited to not-for-profit organizations only.', 'meaning': 'DUO:0000045', 'aliases': ['not for profit organisation use only'], 'deprecated': 'Use data_use_modifier NPU.'},
}

class DuoResearchPurposeEnum(RichEnum):
    """
    DUO classes describing an investigation under OBI:0000066, including biomedical research and its subclasses. The keys are local names derived from the OWL labels.
    """
    # Enum members
    METHOD_DEVELOPMENT = "METHOD_DEVELOPMENT"
    POPULATION_RESEARCH = "POPULATION_RESEARCH"
    ANCESTRY_RESEARCH = "ANCESTRY_RESEARCH"
    AGE_CATEGORY_RESEARCH = "AGE_CATEGORY_RESEARCH"
    GENDER_CATEGORY_RESEARCH = "GENDER_CATEGORY_RESEARCH"
    RESEARCH_CONTROL = "RESEARCH_CONTROL"
    BIOMEDICAL_RESEARCH = "BIOMEDICAL_RESEARCH"
    GENETIC_RESEARCH = "GENETIC_RESEARCH"
    DRUG_DEVELOPMENT_RESEARCH = "DRUG_DEVELOPMENT_RESEARCH"
    DISEASE_CATEGORY_RESEARCH = "DISEASE_CATEGORY_RESEARCH"

# Set metadata after class creation
DuoResearchPurposeEnum._metadata = {
    "METHOD_DEVELOPMENT": {'description': 'An investigation concerning development of methods, algorithms, software or analytical tools.', 'meaning': 'DUO:0000031'},
    "POPULATION_RESEARCH": {'description': 'An investigation concerning a specific population group.', 'meaning': 'DUO:0000032'},
    "ANCESTRY_RESEARCH": {'description': 'An investigation concerning ancestry or population origins.', 'meaning': 'DUO:0000033'},
    "AGE_CATEGORY_RESEARCH": {'description': 'An investigation concerning specific age categories.', 'meaning': 'DUO:0000034'},
    "GENDER_CATEGORY_RESEARCH": {'description': 'An investigation concerning specific gender categories.', 'meaning': 'DUO:0000035'},
    "RESEARCH_CONTROL": {'description': 'An investigation concerning use of data as reference or control material.', 'meaning': 'DUO:0000036'},
    "BIOMEDICAL_RESEARCH": {'description': 'An investigation concerning health, medical, or biomedical research.', 'meaning': 'DUO:0000037'},
    "GENETIC_RESEARCH": {'description': 'Biomedical research concerning genetics (i.e., the study of genes, genetic variations and heredity).', 'meaning': 'DUO:0000038'},
    "DRUG_DEVELOPMENT_RESEARCH": {'description': 'Biomedical research concerning drug development.', 'meaning': 'DUO:0000039'},
    "DISEASE_CATEGORY_RESEARCH": {'description': 'Biomedical research concerning specific diseases.', 'meaning': 'DUO:0000040'},
}

class Hl7ResearchPurposeEnum(RichEnum):
    """
    The HRESCH branch of HL7 v3 ActReason, including HRESCH itself. This snapshot supplies the codes for LinkML validators and Python enums.
    """
    # Enum members
    HRESCH = "HRESCH"
    BIORCH = "BIORCH"
    CLINTRCH = "CLINTRCH"
    CLINTRCHNPC = "CLINTRCHNPC"
    CLINTRCHPC = "CLINTRCHPC"
    PRECLINTRCH = "PRECLINTRCH"
    DSRCH = "DSRCH"
    POARCH = "POARCH"
    TRANSRCH = "TRANSRCH"

# Set metadata after class creation
Hl7ResearchPurposeEnum._metadata = {
    "HRESCH": {'description': 'To perform one or more operations on information for conducting scientific investigations to obtain health care knowledge. Use of the data iincludes basic and applied research such as biomedical, population origin or ancestry, translational research, and disease, discipline, specialty specific healthcare research and clinical trial research.', 'meaning': 'ActReason:HRESCH'},
    "BIORCH": {'description': 'To perform one or more operations on information for conducting scientific investigations to obtain health care knowledge. Use of the data must be related to specified biomedical basic or applied research. For example, research on rare plants to determine whether biologic properties may be useful for pharmaceutical development. May be used in combination with clinical trial and other healthcare research purposes of use.', 'meaning': 'ActReason:BIORCH'},
    "CLINTRCH": {'description': 'To perform one or more operations on information for conducting scientific investigations in accordance with clinical trial protocols to obtain health care knowledge.', 'meaning': 'ActReason:CLINTRCH'},
    "CLINTRCHNPC": {'description': 'To perform one or more operations on information for conducting scientific investigations in accordance with clinical trial protocols to obtain health care knowledge without provision of patient care. May be post-coordinated or used with other purposes of use such as disease, discipline, specialty, population origins or ancestry, translational healthcare research. For example, a clinical trial conducted on laboratory specimens collected from a specified patient population.', 'meaning': 'ActReason:CLINTRCHNPC'},
    "CLINTRCHPC": {'description': 'To perform one or more operations on information for conducting scientific investigations with patient care in accordance with clinical trial protocols to obtain health care knowledge. May be post-coordinated or used with other purposes of use such as disease, discipline, specialty, population origins or ancestry, translational healthcare research. For example, an "off-label" drug used for cancer therapy administer to a specified patient population.', 'meaning': 'ActReason:CLINTRCHPC'},
    "PRECLINTRCH": {'description': 'To perform one or more operations on information in preparation for conducting scientific investigation to obtain health care knowledge, such as research on animals or review of patient health records, to determine the feasibility of a clinical trial study; assist with protocol design; or in preparation for institutional review board or ethics committee approval process. May be post-coordinated or used with other purposes of use such as disease, discipline, specialty, population origins or ancestry, translational healthcare research.', 'meaning': 'ActReason:PRECLINTRCH'},
    "DSRCH": {'description': 'To perform one or more operations on information for conducting scientific investigations to obtain health care knowledge. Use of the data must be related to specified conditions, diagnosis, or disease healthcare research. For example, conducting cancer research by testing reaction of tumor cells to certain biologics. May be used in combination with clinical trial and other healthcare research purposes of use.', 'meaning': 'ActReason:DSRCH'},
    "POARCH": {'description': 'To perform one or more operations on information, including genealogical pedigrees, historical records, surveys, family health data, health records, and genetic information, for conducting scientific investigations to obtain health care knowledge. Use of the data must be related to population origins and/or ancestry healthcare research. For example, gathering genetic specimens from a specific population in order to determine the ancestry and population origins of that group. May be used in combination with clinical trial and other healthcare research purposes of use.', 'meaning': 'ActReason:POARCH'},
    "TRANSRCH": {'description': 'To perform one or more operations on information for conducting scientific investigations to obtain health care knowledge related to evidence based medicine during the course of providing healthcare treatment. Sometimes referred to as "bench to bedside", which is the iterative feedback loop between healthcare research and clinical trials with input from information collected in the course of routine provision of healthcare. For example, by extending a patient encounter to conduct a survey related to a research topic such as attitudes about use of a wellness device that a patient agreed to use. May be used in combination with clinical trial and other healthcare research purposes of use.', 'meaning': 'ActReason:TRANSRCH'},
}

__all__ = [
    "DataUsePermissionEnum",
    "DataUseModifierEnum",
    "DuoResearchPurposeEnum",
    "Hl7ResearchPurposeEnum",
]