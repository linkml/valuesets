"""
Common Value Sets - Rich Enum Collection

This module provides convenient access to all enum definitions.
Each enum includes rich metadata (descriptions, ontology mappings, annotations)
while maintaining full Python enum compatibility.

Usage:
    from valuesets.enums import Presenceenum, AnatomicalSide
    
    # Or import everything
    from valuesets.enums import *
"""

# flake8: noqa

# Academic domain
from .academic.organizations import USDOENationalLaboratoryEnum, USFederalFundingAgencyEnum, NIHInstituteCenterEnum, StandardsOrganizationEnum, UNSpecializedAgencyEnum
from .academic.research import PublicationType, COARVersionType, PeerReviewStatus, AcademicDegree, LicenseType, ResearchField, FundingType, ManuscriptSection, ResearchRole, OpenAccessType, CitationStyle

# Analytical_Chemistry domain
from .analytical_chemistry.mass_spectrometry import RelativeTimeEnum, PresenceEnum, MassSpectrometerFileFormat, MassSpectrometerVendor, ChromatographyType, DerivatizationMethod, MetabolomicsAssayType, AnalyticalControlType

# Bio domain
from .bio.assays.enzymology import EnzymologyAssayEnum
from .bio.assays.immunology import ImmunologyAssayEnum
from .bio.assays.nf_osi_assays import SequencingAssayEnum, ImagingAssayEnum, MassSpectrometryAssayEnum, CellBasedAssayEnum, ClinicalBehavioralAssayEnum
from .bio.assays.protein_engineering import ProteinEngineeringAssayEnum
from .bio.assays.toxicology import ToxicologyAssayEnum
from .bio.bgc_categories import BgcCategoryEnum
from .bio.biological_colors import EyeColorEnum, HairColorEnum, FlowerColorEnum, AnimalCoatColorEnum, SkinToneEnum, PlantLeafColorEnum
from .bio.biosafety import BiosafetyLevelEnum
from .bio.cell_cycle import CellCyclePhase, MitoticPhase, CellCycleCheckpoint, MeioticPhase, CellCycleRegulator, CellProliferationState, DNADamageResponse
from .bio.cell_free_expression import CellFreeExpressionSystemEnum, CellFreeReactionFormatEnum, EnergyRegenerationSubstrateEnum, CellFreeApplicationEnum
from .bio.currency_chemicals import CurrencyChemical
from .bio.darwin_core_establishment import DarwinCoreEstablishmentMeans, DarwinCoreDegreeOfEstablishment
from .bio.developmental_stages import HumanDevelopmentalStage, MouseDevelopmentalStage, HumanAgeGroupEnum, MousePostnatalAgeGroupEnum
from .bio.expression_units import ExpressionUnitEnum, ConcentrationUnitEnum, TimeUnitEnum
from .bio.gene_perturbation import GenePerturbationMethodEnum, GeneKnockoutMethodEnum, GenotypeEnum, VectorTypeEnum
from .bio.genome_assemblies import SequenceIdentifierConvention, HumanGenomeBuild, ModelOrganismGenomeBuild, HumanChromosome, MouseChromosome, RatChromosome, ZebrafishChromosome, ChickenChromosome, CElegansChromosome, MarmosetChromosome
from .bio.genome_features import GenomeFeatureType
from .bio.genomics import GenomicFileCompression, GenomicIntervalConvention, GenomicIndexType, AlignmentSortOrder, CdsPhaseType, ContigCollectionType, StrandType, SequenceType
from .bio.go_aspect import GOAspect
from .bio.go_causality import CausalPredicateEnum
from .bio.go_evidence import GOEvidenceCode, GOElectronicMethods
from .bio.insdc_geographic_locations import InsdcGeographicLocationEnum
from .bio.insdc_missing_values import InsdcMissingValueEnum
from .bio.lipid_categories import RelativeTimeEnum, PresenceEnum, LipidCategory
from .bio.pato import ColorEnum, ShapeEnum, RelativeChangeEnum, IntensityEnum, TextureEnum, PATOBiologicalSexEnum, MaturityEnum, ViabilityEnum, CellularityEnum, SpatialPatternEnum
from .bio.plant_biology import PlantSexualSystem
from .bio.plant_developmental_stages import PlantDevelopmentalStage
from .bio.plant_experimental_conditions import PlantStudyConditionEnum, SeasonalEnvironmentExposureEnum, EcologicalEnvironmentExposureEnum, PlantGrowthMediumExposureEnum
from .bio.plant_sex import PlantSexEnum
from .bio.protein_evidence import ProteinEvidenceForExistence, RefSeqStatusType
from .bio.protein_structure_features import SecondaryStructureType, LocalStructuralFeature
from .bio.proteomics_standards import RelativeTimeEnum, PresenceEnum, PeakAnnotationSeriesLabel, PeptideIonSeries, MassErrorUnit
from .bio.psi_mi import InteractionDetectionMethod, InteractionType, ExperimentalRole, BiologicalRole, ParticipantIdentificationMethod, FeatureType, InteractorType, ConfidenceScore, ExperimentalPreparation
from .bio.relationship_to_oxygen import RelToOxygenEnum
from .bio.sequence_alphabets import DNABaseEnum, DNABaseExtendedEnum, RNABaseEnum, RNABaseExtendedEnum, AminoAcidEnum, AminoAcidExtendedEnum, CodonEnum, NucleotideModificationEnum, SequenceQualityEnum
from .bio.sequence_chemistry import IUPACNucleotideCode, StandardAminoAcid, IUPACAminoAcidCode, SequenceAlphabet, SequenceQualityEncoding, GeneticCodeTable, SequenceStrand, SequenceTopology, SequenceModality
from .bio.sequencing_platforms import SequencingPlatform, SequencingChemistry, LibraryPreparation, SequencingApplication, ReadType, SequenceFileFormat, DataProcessingLevel
from .bio.specimen_processing import SpecimenPreparationMethodEnum, TissuePreservationEnum, SpecimenCollectionMethodEnum, SpecimenTypeEnum, AnalyteTypeEnum, SourceMaterialTypeEnum, SpecimenCreationActivityTypeEnum, SpecimenProcessingActivityTypeEnum, SpecimenQualityObservationTypeEnum, SpecimenQualityObservationMethodEnum, SpecimenQuantityObservationTypeEnum, SectionLocationEnum
from .bio.structural_biology import SampleType, StructuralBiologyTechnique, CryoEMPreparationType, CryoEMGridType, VitrificationMethod, CrystallizationMethod, XRaySource, Detector, WorkflowType, FileFormat, DataType, ProcessingStatus, CoordinationGeometry, MetalLigandType, ProteinModificationType
from .bio.taxonomy import CommonOrganismTaxaEnum, TaxonomicRank, BiologicalKingdom
from .bio.transplantation import TransplantationTypeEnum, XenograftModelEnum, ModelSystemTypeEnum
from .bio.trophic_levels import TrophicLevelEnum
from .bio.uniprot_species import UniProtSpeciesCode
from .bio.viral_genome_types import ViralGenomeTypeEnum

# Bioprocessing domain
from .bioprocessing.biomanufacturing import BiomanufacturingScaleType, BioproductCategoryType, BioprocessOptimizationType
from .bioprocessing.scale_up import ProcessScaleEnum, BioreactorTypeEnum, FermentationModeEnum, OxygenationStrategyEnum, AgitationTypeEnum, DownstreamProcessEnum, FeedstockTypeEnum, ProductTypeEnum, SterilizationMethodEnum

# Business domain
from .business.currencies import CurrencyCode
from .business.human_resources import EmploymentTypeEnum, JobLevelEnum, HRFunctionEnum, CompensationTypeEnum, PerformanceRatingEnum, RecruitmentSourceEnum, TrainingTypeEnum, EmployeeStatusEnum, WorkArrangementEnum, BenefitsCategoryEnum
from .business.industry_classifications import NAICSSectorEnum, EconomicSectorEnum, BusinessActivityTypeEnum, IndustryMaturityEnum, MarketStructureEnum, IndustryRegulationLevelEnum
from .business.management_operations import ManagementMethodologyEnum, StrategicFrameworkEnum, OperationalModelEnum, PerformanceMeasurementEnum, DecisionMakingStyleEnum, LeadershipStyleEnum, BusinessProcessTypeEnum
from .business.organizational_structures import LegalEntityTypeEnum, OrganizationalStructureEnum, ManagementLevelEnum, CorporateGovernanceRoleEnum, BusinessOwnershipTypeEnum, BusinessSizeClassificationEnum, BusinessLifecycleStageEnum
from .business.quality_management import QualityStandardEnum, QualityMethodologyEnum, QualityControlTechniqueEnum, QualityAssuranceLevelEnum, ProcessImprovementApproachEnum, QualityMaturityLevelEnum
from .business.supply_chain import ProcurementTypeEnum, VendorCategoryEnum, SupplyChainStrategyEnum, LogisticsOperationEnum, SourcingStrategyEnum, SupplierRelationshipTypeEnum, InventoryManagementApproachEnum

# Chemistry domain
from .chemistry.chemical_entities import SubatomicParticleEnum, BondTypeEnum, PeriodicTableBlockEnum, ElementFamilyEnum, ElementMetallicClassificationEnum, HardOrSoftEnum, BronstedAcidBaseRoleEnum, LewisAcidBaseRoleEnum, OxidationStateEnum, ChiralityEnum, NanostructureMorphologyEnum
from .chemistry.identifiers import ChemicalIdentifierScheme
from .chemistry.reaction_directionality import RelativeTimeEnum, PresenceEnum, ReactionDirectionality
from .chemistry.reactions import ReactionTypeEnum, ReactionMechanismEnum, CatalystTypeEnum, ReactionConditionEnum, ReactionRateOrderEnum, EnzymeClassEnum, SolventClassEnum, ThermodynamicParameterEnum

# Clinical domain
from .clinical.gene2phenotype import G2PConfidenceCategory, G2PAllelicRequirement, G2PCrossCuttingModifier, G2PMolecularMechanism, G2PMolecularMechanismSynopsis, G2PMolecularMechanismSupport, G2PMechanismEvidenceCategory, G2PFunctionEvidence, G2PFunctionalAlterationEvidence, G2PModelsEvidence, G2PRescueEvidence, G2PVariantConsequence, G2PVariantTypeGroup, G2PVariantType, G2PPanel
from .clinical.genetics import ModeOfInheritance
from .clinical.nih_demographics import RaceOMB1997Enum, EthnicityOMB1997Enum, BiologicalSexEnum, AgeGroupEnum, ParticipantVitalStatusEnum, RecruitmentStatusEnum, StudyPhaseEnum
from .clinical.phenopackets import KaryotypicSexEnum, PhenotypicSexEnum, AllelicStateEnum, LateralityEnum, OnsetTimingEnum, ACMGPathogenicityEnum, TherapeuticActionabilityEnum, InterpretationProgressEnum, RegimenStatusEnum, DrugResponseEnum
from .clinical.provenance import ConditionProvenanceEnum, VisitProvenanceEnum, DrugExposureProvenanceEnum, StatusEnum, HistoricalStatusEnum, ResearchProjectTypeEnum

# Computational_Modeling domain
from .computational_modeling.model_context import ModelBiologicalScale, ModelPurpose, ModelSubjectSpecificity, ModelDataCoupling, ModelParameterizationStatus, ModelDerivation
from .computational_modeling.model_formalism import ModelingParadigm, ModelStateVariableType, ModelTimeRepresentation, ModelStochasticity, ModelSpatialRepresentation, ModelEntityResolution, ModelSpecificationStyle, ModelingFramework
from .computational_modeling.model_formats import ModelEncodingFormat, SbmlPackage, SimulationExperimentFormat, ModelPackagingFormat
from .computational_modeling.modeling_software import ModelingSoftwareRole, ModelingSoftware
from .computational_modeling.simulation_methods import ModelAnalysisTask, CommonSimulationAlgorithm

# Computing domain
from .computing.croissant_ml import MLDataType, DatasetEncodingFormat, DatasetSplitType, MLLicenseType, MLFieldRole, CompressionFormat, MLMediaType, MLModalityType
from .computing.data_centers import DataCenterCoolingType, DataCenterTierLevel
from .computing.file_formats import ImageFileFormatEnum, DocumentFormatEnum, DataFormatEnum, ArchiveFormatEnum, VideoFormatEnum, AudioFormatEnum, ProgrammingLanguageFileEnum, NetworkProtocolEnum
from .computing.frontier_ai_models import FrontierModelEnum
from .computing.geospatial_formats import GeospatialRasterFormat, GeospatialVectorFormat
from .computing.maturity_levels import TechnologyReadinessLevel, SoftwareMaturityLevel, CapabilityMaturityLevel, StandardsMaturityLevel, ProjectMaturityLevel, DataMaturityLevel, OpenSourceMaturityLevel
from .computing.microelectronics import SemiconductorMaterialType, ChipFabricationNodeType
from .computing.mime_types import MimeType, MimeTypeCategory, TextCharset, CompressionType
from .computing.ontologies import OWLProfileEnum
from .computing.quantum import QubitType, QuantumAlgorithmCategoryType
from .computing.systems_engineering import SystemLifeCycleProcess15288
from .computing.verification_validation_ieee_1012 import VerificationValidationProcessIEEE1012

# Core domain
from .confidence_levels import RelativeTimeEnum, PresenceEnum, ConfidenceLevel, CIOConfidenceLevel, OBCSCertaintyLevel, IPCCLikelihoodScale, IPCCConfidenceLevel, NCITFivePointConfidenceScale
from .contributor import ContributorType
from .core import RelativeTimeEnum, PresenceEnum
from .demographics import EducationLevel, MaritalStatus, EmploymentStatus, HousingStatus, GenderIdentity, OmbRaceCategory, OmbEthnicityCategory
from .ecological_interactions import RelativeTimeEnum, PresenceEnum, BioticInteractionType
from .health import VitalStatusEnum
from .healthcare import HealthcareEncounterClassification
from .investigation import CaseOrControlEnum, PlannedProcessCompletionStatus
from .mining_processing import RelativeTimeEnum, PresenceEnum, MineralogyFeedstockClass, BeneficiationPathway, InSituChemistryRegime, ExtractableTargetElement, SensorWhileDrillingFeature, ProcessPerformanceMetric, BioleachOrganism, BioleachMode, AutonomyLevel, RegulatoryConstraint
from .statistics import PredictionOutcomeType
from .stewardship import ValueSetStewardEnum

# Data domain
from .data.data_absent_reason import DataAbsentEnum
from .data.data_use import DataUsePermissionEnum, DataUseModifierEnum, DuoResearchPurposeEnum, Hl7ResearchPurposeEnum

# Data_Catalog domain
from .data_catalog.access import AccessRights, DatasetStatus, UpdateFrequency, DataServiceType
from .data_catalog.contributor_roles import DataCiteContributorType
from .data_catalog.relations import DataCiteRelationType
from .data_catalog.resource_types import DataCiteResourceType

# Data_Science domain
from .data_science.binary_classification import BinaryClassificationEnum, SpamClassificationEnum, AnomalyDetectionEnum, ChurnClassificationEnum, FraudDetectionEnum
from .data_science.emotion_classification import BasicEmotionEnum, ExtendedEmotionEnum
from .data_science.priority_severity import PriorityLevelEnum, SeverityLevelEnum, ConfidenceLevelEnum
from .data_science.quality_control import QualityControlEnum, DefectClassificationEnum
from .data_science.sentiment_analysis import SentimentClassificationEnum, FineSentimentClassificationEnum
from .data_science.text_classification import NewsTopicCategoryEnum, ToxicityClassificationEnum, IntentClassificationEnum

# Earth_Science domain
from .earth_science.canadian_soil_water import CanadianSoilDrainageClass, CanadianSoilWaterTableClass
from .earth_science.collection_methods import SESARCollectionMethod
from .earth_science.fao_soil import FAOSoilType
from .earth_science.hydrogeology import AquiferType, GroundwaterProcessType, HydrogeologyWellType
from .earth_science.material_types import SESARMaterialType
from .earth_science.physiographic_features import SESARPhysiographicFeature
from .earth_science.remote_sensing import RemoteSensingPlatformType, RemoteSensingDataType
from .earth_science.sample_types import SESARSampleType
from .earth_science.subsurface import SubsurfaceFormationType, GeophysicalMethodType, SubsurfacePropertyType
from .earth_science.water_resources import WaterResourceType, WaterUseCategoryType, WaterQualityParameterType

# Energy domain
from .energy.energy import EnergySource, EnergyUnit, PowerUnit, EnergyEfficiencyRating, BuildingEnergyStandard, GridType, BatteryType, PVCellType, PVSystemType, EnergyStorageType, EmissionScope, CarbonIntensity, ElectricityMarket, CapabilityStatus
from .energy.fossil_fuels import FossilFuelTypeEnum
from .energy.grid import GridComponentType, GridEnergyStorageType, GridManagementStrategyType
from .energy.nuclear.fusion import FusionConfinementType, FusionFuelType, FusionPlasmaParameterType
from .energy.nuclear.nuclear_cleanup import NuclearRemediationType, DecommissioningPhaseType, RadioactiveContaminantType
from .energy.nuclear.nuclear_facilities import NuclearFacilityTypeEnum, PowerPlantStatusEnum, ResearchReactorTypeEnum, FuelCycleFacilityTypeEnum, WasteFacilityTypeEnum, NuclearShipTypeEnum
from .energy.nuclear.nuclear_forensics import NuclearForensicsMethodType, NuclearThreatCategoryType
from .energy.nuclear.nuclear_fuel_cycle import NuclearFuelCycleStageEnum, NuclearFuelFormEnum, EnrichmentProcessEnum
from .energy.nuclear.nuclear_fuels import NuclearFuelTypeEnum, UraniumEnrichmentLevelEnum, FuelFormEnum, FuelAssemblyTypeEnum, FuelCycleStageEnum, FissileIsotopeEnum
from .energy.nuclear.nuclear_operations import ReactorOperatingStateEnum, MaintenanceTypeEnum, LicensingStageEnum, FuelCycleOperationEnum, ReactorControlModeEnum, OperationalProcedureEnum
from .energy.nuclear.nuclear_regulatory import NuclearRegulatoryBodyEnum, RegulatoryFrameworkEnum, LicensingStageEnum, ComplianceStandardEnum, InspectionTypeEnum
from .energy.nuclear.nuclear_safety import INESLevelEnum, EmergencyClassificationEnum, NuclearSecurityCategoryEnum, SafetySystemClassEnum, ReactorSafetyFunctionEnum, DefenseInDepthLevelEnum, RadiationProtectionZoneEnum
from .energy.nuclear.nuclear_waste import IAEAWasteClassificationEnum, NRCWasteClassEnum, WasteHeatGenerationEnum, WasteHalfLifeCategoryEnum, WasteDisposalMethodEnum, WasteSourceEnum, TransuranicWasteCategoryEnum
from .energy.nuclear.reactor_types import ReactorTypeEnum, ReactorGenerationEnum, ReactorCoolantEnum, ReactorModeratorEnum, ReactorNeutronSpectrumEnum, ReactorSizeCategoryEnum
from .energy.renewable.bioenergy import BiomassFeedstockType, BiofuelType, BiofuelGeneration, BioconversionProcess
from .energy.renewable.geothermal import GeothermalSystemType, GeothermalReservoirType, GeothermalWellType, GeothermalApplication, GeothermalResourceTemperature
from .energy.renewable.hydrogen import HydrogenType, HydrogenProductionMethod, HydrogenStorageMethod, HydrogenApplication
from .energy.subsurface_energy import SubsurfaceEnergyResourceType, SubsurfaceStorageType, ReservoirCharacterizationMethodType

# Environmental_Health domain
from .environmental_health.carcinogenicity import IARCCarcinogenicityGroup, EPAIRISCarcinogenicityGroup, NTPCarcinogenicityGroup
from .environmental_health.exposures import AirPollutantEnum, PesticideTypeEnum, HeavyMetalEnum, ExposureRouteEnum, ExposureSourceEnum, WaterContaminantEnum, EndocrineDisruptorEnum, ExposureDurationEnum, SmokingStatusEnum, ExposureStressorTypeEnum, ExposureTransportPathEnum, ExposureFrequencyEnum, StudyPopulationEnum, HHEARExposureAssessedEnum
from .environmental_health.gb_edoh import ExtremeWeatherEventEnum, ExposureAgentCategoryEnum, TemporalAggregationEnum, SpatialResolutionEnum
from .environmental_health.radionuclides import RadionuclideEnum, NORMEnum
from .environmental_health.respiratory_dosimetry import RespiratoryDosimetryReportingLevelEnum, InhalationRouteDetailEnum, AirwayPathModelTypeEnum

# Geography domain
from .geography.geographic_codes import CountryCodeISO2Enum, CountryCodeISO3Enum, USStateCodeEnum, CanadianProvinceCodeEnum, CompassDirection, RelativeDirection, WindDirection, ContinentEnum, UNRegionEnum, LanguageCodeISO6391enum, TimeZoneEnum, CurrencyCodeISO4217Enum

# Health domain
from .health.vaccination import VaccinationStatusEnum, VaccinationPeriodicityEnum, VaccineCategoryEnum

# Industry domain
from .industry.construction import BuildingSystemType, BuildingEnergyPerformanceLevel
from .industry.extractive_industry import ExtractiveIndustryFacilityTypeEnum, ExtractiveIndustryProductTypeEnum, MiningMethodEnum, WellTypeEnum
from .industry.manufacturing import ManufacturingProcessType, SmartManufacturingTechnologyType
from .industry.mining import MiningType, MineralCategory, CriticalMineral, CommonMineral, MiningEquipment, OreGrade, MiningPhase, MiningHazard, EnvironmentalImpact
from .industry.safety_colors import SafetyColorEnum, TrafficLightColorEnum, HazmatColorEnum, FireSafetyColorEnum, MaritimeSignalColorEnum, AviationLightColorEnum, ElectricalWireColorEnum
from .industry.unconventional_resources import UnconventionalMineralResourceType, BioextractionMethodType, TailingCharacterizationType

# Lab_Automation domain
from .lab_automation.autonomous_labs import AutonomousLabComponentType, ExperimentalDesignMethodType, LabAutomationWorkflowType
from .lab_automation.cloud_lab import RelativeTimeEnum, PresenceEnum, LabUnitOperationEnum, CloudLabExperimentEnum
from .lab_automation.devices import LaboratoryDeviceTypeEnum, RoboticArmTypeEnum
from .lab_automation.labware import MicroplateFormatEnum, ContainerTypeEnum, PlateMaterialEnum, PlateCoatingEnum
from .lab_automation.operations import LiquidHandlingOperationEnum, SampleProcessingOperationEnum
from .lab_automation.protocols import WorkflowOrchestrationTypeEnum, SchedulerTypeEnum, ProtocolStateEnum, ExecutionModeEnum, WorkflowErrorHandlingEnum, IntegrationSystemEnum
from .lab_automation.standards import AutomationStandardEnum, CommunicationProtocolEnum, LabwareStandardEnum, IntegrationFeatureEnum
from .lab_automation.thermal_cycling import ThermalCyclerTypeEnum, PCROperationTypeEnum, DetectionModeEnum, PCRPlateTypeEnum, ThermalCyclingStepEnum

# Materials_Science domain
from .materials_science.characterization_methods import MicroscopyMethodEnum, SpectroscopyMethodEnum, ThermalAnalysisMethodEnum, MechanicalTestingMethodEnum
from .materials_science.computational_materials import MaterialsSimulationType, MaterialPropertyPredictionType
from .materials_science.crystal_structures import CrystalSystemEnum, BravaisLatticeEnum
from .materials_science.material_properties import ElectricalConductivityEnum, MagneticPropertyEnum, OpticalPropertyEnum, ThermalConductivityEnum, MechanicalBehaviorEnum
from .materials_science.material_types import MaterialClassEnum, PolymerTypeEnum, MetalTypeEnum, CompositeTypeEnum
from .materials_science.pigments_dyes import TraditionalPigmentEnum, IndustrialDyeEnum, FoodColoringEnum, AutomobilePaintColorEnum
from .materials_science.synthesis_methods import SynthesisMethodEnum, CrystalGrowthMethodEnum, AdditiveManufacturingEnum

# Medical domain
from .medical.clinical import BloodTypeEnum, AnatomicalSystemEnum, MedicalSpecialtyEnum, DrugRouteEnum, VitalSignEnum, DiagnosticTestTypeEnum, SymptomSeverityEnum, AllergyTypeEnum, VaccineTypeEnum, BMIClassificationEnum
from .medical.dicom import DICOMModalityEnum, DICOMValueRepresentationEnum, DICOMAttributeTypeEnum, DICOMTransferSyntaxEnum, DICOMNetworkServiceEnum, DICOMSoftwareToolEnum
from .medical.family_history import FamilyRelationship, FamilyHistoryStatus, GeneticRelationship
from .medical.imaging_data_management import ImagingDataLifecycleStageEnum, ImagingDataSourceTypeEnum, DICOMValidationIssueTypeEnum, ImageQualityMetricEnum, ImagingInteroperabilityStandardEnum, Bridge2AIDataGenerationProjectEnum
from .medical.imaging_deidentification import DICOMDeidentificationMethodEnum, DICOMDeidentificationActionEnum, ImageDeidentificationTargetEnum, DeidentificationRegulatoryFrameworkEnum, DefacingMethodEnum, DefacingToolEnum
from .medical.imaging_platforms import MRIPlatformEnum, MicroscopyPlatformEnum, ImagingSystemPlatformEnum
from .medical.neuroimaging import MRIModalityEnum, MRISequenceTypeEnum, MRIContrastTypeEnum, FMRIParadigmTypeEnum
from .medical.oncology.icdo import TumorTopography, TumorMorphology, TumorBehavior, TumorGrade
from .medical.pediatric_oncology.diagnosis_categories import PediatricOncologyDiagnosisCategory
from .medical.pediatric_oncology.iccc3 import ICCC3MainGroup, ICCC3Subgroup
from .medical.pediatric_oncology.staging.neuroblastoma import INRGSSStage, INSSStage, NeuroblastomaRiskGroup, ImageDefinedRiskFactor

# Physics domain
from .physics.particle_physics import ParticleAcceleratorType, FundamentalParticleType, DetectorType
from .physics.radiation import ElectromagneticRadiationTypeEnum, InfraredRadiationTypeEnum, AcousticRadiationTypeEnum
from .physics.states_of_matter import StateOfMatterEnum

# Preservation domain
from .preservation.digital_objects import DigitalObjectCategory, CopyrightStatus, RightsBasis, PreservationLevelRole, PreservationLevelValue
from .preservation.events import PreservationEventType, PreservationEventOutcome
from .preservation.fixity import CryptographicHashFunction

# Process_Engineering domain
from .process_engineering.process_industries import ProcessIndustryCategory, ProcessOperationMode
from .process_engineering.process_modeling import DesignSimulationMethod, FlowsheetSolutionApproach, ProcessSimulator
from .process_engineering.process_streams import ProcessStreamRole, ProcessStreamPhase, UtilityType
from .process_engineering.thermodynamics import EquationOfStateModel, ActivityCoefficientModel, ThermodynamicPropertyPackage, MixingRuleModel, PoyntingCorrectionMethod
from .process_engineering.unit_operations import UnitOperationType, ProcessEquipmentType

# Publishing domain
from .publishing.arxiv_categories import ArxivCategory
from .publishing.osti_record import OstiWorkflowStatus, OstiAccessLimitation, OstiCollectionType, OstiSensitivityFlag, OstiOrganizationIdentifierType, OstiProductType, OstiOrganizationType, OstiPersonType, OstiContributorType, OstiRelatedIdentifierType, OstiRelationType, OstiIdentifierType, OstiGeolocationType, OstiMediaLocationType

# Social domain
from .social.person_status import PersonStatusEnum
from .social.sdoh import GravitySdohDomainEnum, EducationalAttainmentEnum

# Spatial domain
from .spatial.spatial_qualifiers import SimpleSpatialDirection, AnatomicalSide, AnatomicalRegion, AnatomicalAxis, AnatomicalPlane, SpatialRelationship, CellPolarity, AnatomicalOrientation

# Statistics domain
from .statistics.prediction_outcomes import OutcomeTypeEnum
from .statistics.statistical_tests import StatisticalTestEnum, TTestTypeEnum, NormalityTestEnum, HomoscedasticityTestEnum, PostHocTestEnum, MultipleTestingCorrectionEnum, CorrelationCoefficientEnum, TestTailednessEnum, DistributionalAssumptionEnum, ComparisonObjectiveEnum

# Time domain
from .time.temporal import DayOfWeek, Month, Quarter, Season, TimePeriod, TimeOfDay, BusinessTimeFrame, GeologicalEra, HistoricalPeriod

# Units domain
from .units.measurements import LengthUnitEnum, MassUnitEnum, VolumeUnitEnum, TemperatureUnitEnum, TimeUnitEnum, PressureUnitEnum, ConcentrationUnitEnum, FrequencyUnitEnum, AngleUnitEnum, DataSizeUnitEnum, MassFlowRateUnitEnum, MolarFlowRateUnitEnum, VolumetricFlowRateUnitEnum
from .units.quantity_kinds import QuantityKindEnum

# Visual domain
from .visual.colors import BasicColorEnum, WebColorEnum, X11ColorEnum, ColorSpaceEnum

__all__ = [
    "ACMGPathogenicityEnum",
    "AcademicDegree",
    "AccessRights",
    "AcousticRadiationTypeEnum",
    "ActivityCoefficientModel",
    "AdditiveManufacturingEnum",
    "AgeGroupEnum",
    "AgitationTypeEnum",
    "AirPollutantEnum",
    "AirwayPathModelTypeEnum",
    "AlignmentSortOrder",
    "AllelicStateEnum",
    "AllergyTypeEnum",
    "AminoAcidEnum",
    "AminoAcidExtendedEnum",
    "AnalyteTypeEnum",
    "AnalyticalControlType",
    "AnatomicalAxis",
    "AnatomicalOrientation",
    "AnatomicalPlane",
    "AnatomicalRegion",
    "AnatomicalSide",
    "AnatomicalSystemEnum",
    "AngleUnitEnum",
    "AnimalCoatColorEnum",
    "AnomalyDetectionEnum",
    "AquiferType",
    "ArchiveFormatEnum",
    "ArxivCategory",
    "AudioFormatEnum",
    "AutomationStandardEnum",
    "AutomobilePaintColorEnum",
    "AutonomousLabComponentType",
    "AutonomyLevel",
    "AviationLightColorEnum",
    "BMIClassificationEnum",
    "BasicColorEnum",
    "BasicEmotionEnum",
    "BatteryType",
    "BeneficiationPathway",
    "BenefitsCategoryEnum",
    "BgcCategoryEnum",
    "BinaryClassificationEnum",
    "BioconversionProcess",
    "BioextractionMethodType",
    "BiofuelGeneration",
    "BiofuelType",
    "BioleachMode",
    "BioleachOrganism",
    "BiologicalKingdom",
    "BiologicalRole",
    "BiologicalSexEnum",
    "BiomanufacturingScaleType",
    "BiomassFeedstockType",
    "BioprocessOptimizationType",
    "BioproductCategoryType",
    "BioreactorTypeEnum",
    "BiosafetyLevelEnum",
    "BioticInteractionType",
    "BloodTypeEnum",
    "BondTypeEnum",
    "BravaisLatticeEnum",
    "Bridge2AIDataGenerationProjectEnum",
    "BronstedAcidBaseRoleEnum",
    "BuildingEnergyPerformanceLevel",
    "BuildingEnergyStandard",
    "BuildingSystemType",
    "BusinessActivityTypeEnum",
    "BusinessLifecycleStageEnum",
    "BusinessOwnershipTypeEnum",
    "BusinessProcessTypeEnum",
    "BusinessSizeClassificationEnum",
    "BusinessTimeFrame",
    "CElegansChromosome",
    "CIOConfidenceLevel",
    "COARVersionType",
    "CanadianProvinceCodeEnum",
    "CanadianSoilDrainageClass",
    "CanadianSoilWaterTableClass",
    "CapabilityMaturityLevel",
    "CapabilityStatus",
    "CarbonIntensity",
    "CaseOrControlEnum",
    "CatalystTypeEnum",
    "CausalPredicateEnum",
    "CdsPhaseType",
    "CellBasedAssayEnum",
    "CellCycleCheckpoint",
    "CellCyclePhase",
    "CellCycleRegulator",
    "CellFreeApplicationEnum",
    "CellFreeExpressionSystemEnum",
    "CellFreeReactionFormatEnum",
    "CellPolarity",
    "CellProliferationState",
    "CellularityEnum",
    "ChemicalIdentifierScheme",
    "ChickenChromosome",
    "ChipFabricationNodeType",
    "ChiralityEnum",
    "ChromatographyType",
    "ChurnClassificationEnum",
    "CitationStyle",
    "ClinicalBehavioralAssayEnum",
    "CloudLabExperimentEnum",
    "CodonEnum",
    "ColorEnum",
    "ColorSpaceEnum",
    "CommonMineral",
    "CommonOrganismTaxaEnum",
    "CommonSimulationAlgorithm",
    "CommunicationProtocolEnum",
    "ComparisonObjectiveEnum",
    "CompassDirection",
    "CompensationTypeEnum",
    "ComplianceStandardEnum",
    "CompositeTypeEnum",
    "CompressionFormat",
    "CompressionType",
    "ConcentrationUnitEnum",
    "ConditionProvenanceEnum",
    "ConfidenceLevel",
    "ConfidenceLevelEnum",
    "ConfidenceScore",
    "ContainerTypeEnum",
    "ContigCollectionType",
    "ContinentEnum",
    "ContributorType",
    "CoordinationGeometry",
    "CopyrightStatus",
    "CorporateGovernanceRoleEnum",
    "CorrelationCoefficientEnum",
    "CountryCodeISO2Enum",
    "CountryCodeISO3Enum",
    "CriticalMineral",
    "CryoEMGridType",
    "CryoEMPreparationType",
    "CryptographicHashFunction",
    "CrystalGrowthMethodEnum",
    "CrystalSystemEnum",
    "CrystallizationMethod",
    "CurrencyChemical",
    "CurrencyCode",
    "CurrencyCodeISO4217Enum",
    "DICOMAttributeTypeEnum",
    "DICOMDeidentificationActionEnum",
    "DICOMDeidentificationMethodEnum",
    "DICOMModalityEnum",
    "DICOMNetworkServiceEnum",
    "DICOMSoftwareToolEnum",
    "DICOMTransferSyntaxEnum",
    "DICOMValidationIssueTypeEnum",
    "DICOMValueRepresentationEnum",
    "DNABaseEnum",
    "DNABaseExtendedEnum",
    "DNADamageResponse",
    "DarwinCoreDegreeOfEstablishment",
    "DarwinCoreEstablishmentMeans",
    "DataAbsentEnum",
    "DataCenterCoolingType",
    "DataCenterTierLevel",
    "DataCiteContributorType",
    "DataCiteRelationType",
    "DataCiteResourceType",
    "DataFormatEnum",
    "DataMaturityLevel",
    "DataProcessingLevel",
    "DataServiceType",
    "DataSizeUnitEnum",
    "DataType",
    "DataUseModifierEnum",
    "DataUsePermissionEnum",
    "DatasetEncodingFormat",
    "DatasetSplitType",
    "DatasetStatus",
    "DayOfWeek",
    "DecisionMakingStyleEnum",
    "DecommissioningPhaseType",
    "DefacingMethodEnum",
    "DefacingToolEnum",
    "DefectClassificationEnum",
    "DefenseInDepthLevelEnum",
    "DeidentificationRegulatoryFrameworkEnum",
    "DerivatizationMethod",
    "DesignSimulationMethod",
    "DetectionModeEnum",
    "Detector",
    "DetectorType",
    "DiagnosticTestTypeEnum",
    "DigitalObjectCategory",
    "DistributionalAssumptionEnum",
    "DocumentFormatEnum",
    "DownstreamProcessEnum",
    "DrugExposureProvenanceEnum",
    "DrugResponseEnum",
    "DrugRouteEnum",
    "DuoResearchPurposeEnum",
    "EPAIRISCarcinogenicityGroup",
    "EcologicalEnvironmentExposureEnum",
    "EconomicSectorEnum",
    "EducationLevel",
    "EducationalAttainmentEnum",
    "ElectricalConductivityEnum",
    "ElectricalWireColorEnum",
    "ElectricityMarket",
    "ElectromagneticRadiationTypeEnum",
    "ElementFamilyEnum",
    "ElementMetallicClassificationEnum",
    "EmergencyClassificationEnum",
    "EmissionScope",
    "EmployeeStatusEnum",
    "EmploymentStatus",
    "EmploymentTypeEnum",
    "EndocrineDisruptorEnum",
    "EnergyEfficiencyRating",
    "EnergyRegenerationSubstrateEnum",
    "EnergySource",
    "EnergyStorageType",
    "EnergyUnit",
    "EnrichmentProcessEnum",
    "EnvironmentalImpact",
    "EnzymeClassEnum",
    "EnzymologyAssayEnum",
    "EquationOfStateModel",
    "EthnicityOMB1997Enum",
    "ExecutionModeEnum",
    "ExperimentalDesignMethodType",
    "ExperimentalPreparation",
    "ExperimentalRole",
    "ExposureAgentCategoryEnum",
    "ExposureDurationEnum",
    "ExposureFrequencyEnum",
    "ExposureRouteEnum",
    "ExposureSourceEnum",
    "ExposureStressorTypeEnum",
    "ExposureTransportPathEnum",
    "ExpressionUnitEnum",
    "ExtendedEmotionEnum",
    "ExtractableTargetElement",
    "ExtractiveIndustryFacilityTypeEnum",
    "ExtractiveIndustryProductTypeEnum",
    "ExtremeWeatherEventEnum",
    "EyeColorEnum",
    "FAOSoilType",
    "FMRIParadigmTypeEnum",
    "FamilyHistoryStatus",
    "FamilyRelationship",
    "FeatureType",
    "FeedstockTypeEnum",
    "FermentationModeEnum",
    "FileFormat",
    "FineSentimentClassificationEnum",
    "FireSafetyColorEnum",
    "FissileIsotopeEnum",
    "FlowerColorEnum",
    "FlowsheetSolutionApproach",
    "FoodColoringEnum",
    "FossilFuelTypeEnum",
    "FraudDetectionEnum",
    "FrequencyUnitEnum",
    "FrontierModelEnum",
    "FuelAssemblyTypeEnum",
    "FuelCycleFacilityTypeEnum",
    "FuelCycleOperationEnum",
    "FuelCycleStageEnum",
    "FuelFormEnum",
    "FundamentalParticleType",
    "FundingType",
    "FusionConfinementType",
    "FusionFuelType",
    "FusionPlasmaParameterType",
    "G2PAllelicRequirement",
    "G2PConfidenceCategory",
    "G2PCrossCuttingModifier",
    "G2PFunctionEvidence",
    "G2PFunctionalAlterationEvidence",
    "G2PMechanismEvidenceCategory",
    "G2PModelsEvidence",
    "G2PMolecularMechanism",
    "G2PMolecularMechanismSupport",
    "G2PMolecularMechanismSynopsis",
    "G2PPanel",
    "G2PRescueEvidence",
    "G2PVariantConsequence",
    "G2PVariantType",
    "G2PVariantTypeGroup",
    "GOAspect",
    "GOElectronicMethods",
    "GOEvidenceCode",
    "GenderIdentity",
    "GeneKnockoutMethodEnum",
    "GenePerturbationMethodEnum",
    "GeneticCodeTable",
    "GeneticRelationship",
    "GenomeFeatureType",
    "GenomicFileCompression",
    "GenomicIndexType",
    "GenomicIntervalConvention",
    "GenotypeEnum",
    "GeologicalEra",
    "GeophysicalMethodType",
    "GeospatialRasterFormat",
    "GeospatialVectorFormat",
    "GeothermalApplication",
    "GeothermalReservoirType",
    "GeothermalResourceTemperature",
    "GeothermalSystemType",
    "GeothermalWellType",
    "GravitySdohDomainEnum",
    "GridComponentType",
    "GridEnergyStorageType",
    "GridManagementStrategyType",
    "GridType",
    "GroundwaterProcessType",
    "HHEARExposureAssessedEnum",
    "HRFunctionEnum",
    "HairColorEnum",
    "HardOrSoftEnum",
    "HazmatColorEnum",
    "HealthcareEncounterClassification",
    "HeavyMetalEnum",
    "HistoricalPeriod",
    "HistoricalStatusEnum",
    "Hl7ResearchPurposeEnum",
    "HomoscedasticityTestEnum",
    "HousingStatus",
    "HumanAgeGroupEnum",
    "HumanChromosome",
    "HumanDevelopmentalStage",
    "HumanGenomeBuild",
    "HydrogenApplication",
    "HydrogenProductionMethod",
    "HydrogenStorageMethod",
    "HydrogenType",
    "HydrogeologyWellType",
    "IAEAWasteClassificationEnum",
    "IARCCarcinogenicityGroup",
    "ICCC3MainGroup",
    "ICCC3Subgroup",
    "INESLevelEnum",
    "INRGSSStage",
    "INSSStage",
    "IPCCConfidenceLevel",
    "IPCCLikelihoodScale",
    "IUPACAminoAcidCode",
    "IUPACNucleotideCode",
    "ImageDefinedRiskFactor",
    "ImageDeidentificationTargetEnum",
    "ImageFileFormatEnum",
    "ImageQualityMetricEnum",
    "ImagingAssayEnum",
    "ImagingDataLifecycleStageEnum",
    "ImagingDataSourceTypeEnum",
    "ImagingInteroperabilityStandardEnum",
    "ImagingSystemPlatformEnum",
    "ImmunologyAssayEnum",
    "InSituChemistryRegime",
    "IndustrialDyeEnum",
    "IndustryMaturityEnum",
    "IndustryRegulationLevelEnum",
    "InfraredRadiationTypeEnum",
    "InhalationRouteDetailEnum",
    "InsdcGeographicLocationEnum",
    "InsdcMissingValueEnum",
    "InspectionTypeEnum",
    "IntegrationFeatureEnum",
    "IntegrationSystemEnum",
    "IntensityEnum",
    "IntentClassificationEnum",
    "InteractionDetectionMethod",
    "InteractionType",
    "InteractorType",
    "InterpretationProgressEnum",
    "InventoryManagementApproachEnum",
    "JobLevelEnum",
    "KaryotypicSexEnum",
    "LabAutomationWorkflowType",
    "LabUnitOperationEnum",
    "LaboratoryDeviceTypeEnum",
    "LabwareStandardEnum",
    "LanguageCodeISO6391enum",
    "LateralityEnum",
    "LeadershipStyleEnum",
    "LegalEntityTypeEnum",
    "LengthUnitEnum",
    "LewisAcidBaseRoleEnum",
    "LibraryPreparation",
    "LicenseType",
    "LicensingStageEnum",
    "LipidCategory",
    "LiquidHandlingOperationEnum",
    "LocalStructuralFeature",
    "LogisticsOperationEnum",
    "MLDataType",
    "MLFieldRole",
    "MLLicenseType",
    "MLMediaType",
    "MLModalityType",
    "MRIContrastTypeEnum",
    "MRIModalityEnum",
    "MRIPlatformEnum",
    "MRISequenceTypeEnum",
    "MagneticPropertyEnum",
    "MaintenanceTypeEnum",
    "ManagementLevelEnum",
    "ManagementMethodologyEnum",
    "ManufacturingProcessType",
    "ManuscriptSection",
    "MaritalStatus",
    "MaritimeSignalColorEnum",
    "MarketStructureEnum",
    "MarmosetChromosome",
    "MassErrorUnit",
    "MassFlowRateUnitEnum",
    "MassSpectrometerFileFormat",
    "MassSpectrometerVendor",
    "MassSpectrometryAssayEnum",
    "MassUnitEnum",
    "MaterialClassEnum",
    "MaterialPropertyPredictionType",
    "MaterialsSimulationType",
    "MaturityEnum",
    "MechanicalBehaviorEnum",
    "MechanicalTestingMethodEnum",
    "MedicalSpecialtyEnum",
    "MeioticPhase",
    "MetabolomicsAssayType",
    "MetalLigandType",
    "MetalTypeEnum",
    "MicroplateFormatEnum",
    "MicroscopyMethodEnum",
    "MicroscopyPlatformEnum",
    "MimeType",
    "MimeTypeCategory",
    "MineralCategory",
    "MineralogyFeedstockClass",
    "MiningEquipment",
    "MiningHazard",
    "MiningMethodEnum",
    "MiningPhase",
    "MiningType",
    "MitoticPhase",
    "MixingRuleModel",
    "ModeOfInheritance",
    "ModelAnalysisTask",
    "ModelBiologicalScale",
    "ModelDataCoupling",
    "ModelDerivation",
    "ModelEncodingFormat",
    "ModelEntityResolution",
    "ModelOrganismGenomeBuild",
    "ModelPackagingFormat",
    "ModelParameterizationStatus",
    "ModelPurpose",
    "ModelSpatialRepresentation",
    "ModelSpecificationStyle",
    "ModelStateVariableType",
    "ModelStochasticity",
    "ModelSubjectSpecificity",
    "ModelSystemTypeEnum",
    "ModelTimeRepresentation",
    "ModelingFramework",
    "ModelingParadigm",
    "ModelingSoftware",
    "ModelingSoftwareRole",
    "MolarFlowRateUnitEnum",
    "Month",
    "MouseChromosome",
    "MouseDevelopmentalStage",
    "MousePostnatalAgeGroupEnum",
    "MultipleTestingCorrectionEnum",
    "NAICSSectorEnum",
    "NCITFivePointConfidenceScale",
    "NIHInstituteCenterEnum",
    "NORMEnum",
    "NRCWasteClassEnum",
    "NTPCarcinogenicityGroup",
    "NanostructureMorphologyEnum",
    "NetworkProtocolEnum",
    "NeuroblastomaRiskGroup",
    "NewsTopicCategoryEnum",
    "NormalityTestEnum",
    "NuclearFacilityTypeEnum",
    "NuclearForensicsMethodType",
    "NuclearFuelCycleStageEnum",
    "NuclearFuelFormEnum",
    "NuclearFuelTypeEnum",
    "NuclearRegulatoryBodyEnum",
    "NuclearRemediationType",
    "NuclearSecurityCategoryEnum",
    "NuclearShipTypeEnum",
    "NuclearThreatCategoryType",
    "NucleotideModificationEnum",
    "OBCSCertaintyLevel",
    "OWLProfileEnum",
    "OmbEthnicityCategory",
    "OmbRaceCategory",
    "OnsetTimingEnum",
    "OpenAccessType",
    "OpenSourceMaturityLevel",
    "OperationalModelEnum",
    "OperationalProcedureEnum",
    "OpticalPropertyEnum",
    "OreGrade",
    "OrganizationalStructureEnum",
    "OstiAccessLimitation",
    "OstiCollectionType",
    "OstiContributorType",
    "OstiGeolocationType",
    "OstiIdentifierType",
    "OstiMediaLocationType",
    "OstiOrganizationIdentifierType",
    "OstiOrganizationType",
    "OstiPersonType",
    "OstiProductType",
    "OstiRelatedIdentifierType",
    "OstiRelationType",
    "OstiSensitivityFlag",
    "OstiWorkflowStatus",
    "OutcomeTypeEnum",
    "OxidationStateEnum",
    "OxygenationStrategyEnum",
    "PATOBiologicalSexEnum",
    "PCROperationTypeEnum",
    "PCRPlateTypeEnum",
    "PVCellType",
    "PVSystemType",
    "ParticipantIdentificationMethod",
    "ParticipantVitalStatusEnum",
    "ParticleAcceleratorType",
    "PeakAnnotationSeriesLabel",
    "PediatricOncologyDiagnosisCategory",
    "PeerReviewStatus",
    "PeptideIonSeries",
    "PerformanceMeasurementEnum",
    "PerformanceRatingEnum",
    "PeriodicTableBlockEnum",
    "PersonStatusEnum",
    "PesticideTypeEnum",
    "PhenotypicSexEnum",
    "PlannedProcessCompletionStatus",
    "PlantDevelopmentalStage",
    "PlantGrowthMediumExposureEnum",
    "PlantLeafColorEnum",
    "PlantSexEnum",
    "PlantSexualSystem",
    "PlantStudyConditionEnum",
    "PlateCoatingEnum",
    "PlateMaterialEnum",
    "PolymerTypeEnum",
    "PostHocTestEnum",
    "PowerPlantStatusEnum",
    "PowerUnit",
    "PoyntingCorrectionMethod",
    "PredictionOutcomeType",
    "PresenceEnum",
    "PreservationEventOutcome",
    "PreservationEventType",
    "PreservationLevelRole",
    "PreservationLevelValue",
    "PressureUnitEnum",
    "PriorityLevelEnum",
    "ProcessEquipmentType",
    "ProcessImprovementApproachEnum",
    "ProcessIndustryCategory",
    "ProcessOperationMode",
    "ProcessPerformanceMetric",
    "ProcessScaleEnum",
    "ProcessSimulator",
    "ProcessStreamPhase",
    "ProcessStreamRole",
    "ProcessingStatus",
    "ProcurementTypeEnum",
    "ProductTypeEnum",
    "ProgrammingLanguageFileEnum",
    "ProjectMaturityLevel",
    "ProteinEngineeringAssayEnum",
    "ProteinEvidenceForExistence",
    "ProteinModificationType",
    "ProtocolStateEnum",
    "PublicationType",
    "QualityAssuranceLevelEnum",
    "QualityControlEnum",
    "QualityControlTechniqueEnum",
    "QualityMaturityLevelEnum",
    "QualityMethodologyEnum",
    "QualityStandardEnum",
    "QuantityKindEnum",
    "QuantumAlgorithmCategoryType",
    "Quarter",
    "QubitType",
    "RNABaseEnum",
    "RNABaseExtendedEnum",
    "RaceOMB1997Enum",
    "RadiationProtectionZoneEnum",
    "RadioactiveContaminantType",
    "RadionuclideEnum",
    "RatChromosome",
    "ReactionConditionEnum",
    "ReactionDirectionality",
    "ReactionMechanismEnum",
    "ReactionRateOrderEnum",
    "ReactionTypeEnum",
    "ReactorControlModeEnum",
    "ReactorCoolantEnum",
    "ReactorGenerationEnum",
    "ReactorModeratorEnum",
    "ReactorNeutronSpectrumEnum",
    "ReactorOperatingStateEnum",
    "ReactorSafetyFunctionEnum",
    "ReactorSizeCategoryEnum",
    "ReactorTypeEnum",
    "ReadType",
    "RecruitmentSourceEnum",
    "RecruitmentStatusEnum",
    "RefSeqStatusType",
    "RegimenStatusEnum",
    "RegulatoryConstraint",
    "RegulatoryFrameworkEnum",
    "RelToOxygenEnum",
    "RelativeChangeEnum",
    "RelativeDirection",
    "RelativeTimeEnum",
    "RemoteSensingDataType",
    "RemoteSensingPlatformType",
    "ResearchField",
    "ResearchProjectTypeEnum",
    "ResearchReactorTypeEnum",
    "ResearchRole",
    "ReservoirCharacterizationMethodType",
    "RespiratoryDosimetryReportingLevelEnum",
    "RightsBasis",
    "RoboticArmTypeEnum",
    "SESARCollectionMethod",
    "SESARMaterialType",
    "SESARPhysiographicFeature",
    "SESARSampleType",
    "SafetyColorEnum",
    "SafetySystemClassEnum",
    "SampleProcessingOperationEnum",
    "SampleType",
    "SbmlPackage",
    "SchedulerTypeEnum",
    "Season",
    "SeasonalEnvironmentExposureEnum",
    "SecondaryStructureType",
    "SectionLocationEnum",
    "SemiconductorMaterialType",
    "SensorWhileDrillingFeature",
    "SentimentClassificationEnum",
    "SequenceAlphabet",
    "SequenceFileFormat",
    "SequenceIdentifierConvention",
    "SequenceModality",
    "SequenceQualityEncoding",
    "SequenceQualityEnum",
    "SequenceStrand",
    "SequenceTopology",
    "SequenceType",
    "SequencingApplication",
    "SequencingAssayEnum",
    "SequencingChemistry",
    "SequencingPlatform",
    "SeverityLevelEnum",
    "ShapeEnum",
    "SimpleSpatialDirection",
    "SimulationExperimentFormat",
    "SkinToneEnum",
    "SmartManufacturingTechnologyType",
    "SmokingStatusEnum",
    "SoftwareMaturityLevel",
    "SolventClassEnum",
    "SourceMaterialTypeEnum",
    "SourcingStrategyEnum",
    "SpamClassificationEnum",
    "SpatialPatternEnum",
    "SpatialRelationship",
    "SpatialResolutionEnum",
    "SpecimenCollectionMethodEnum",
    "SpecimenCreationActivityTypeEnum",
    "SpecimenPreparationMethodEnum",
    "SpecimenProcessingActivityTypeEnum",
    "SpecimenQualityObservationMethodEnum",
    "SpecimenQualityObservationTypeEnum",
    "SpecimenQuantityObservationTypeEnum",
    "SpecimenTypeEnum",
    "SpectroscopyMethodEnum",
    "StandardAminoAcid",
    "StandardsMaturityLevel",
    "StandardsOrganizationEnum",
    "StateOfMatterEnum",
    "StatisticalTestEnum",
    "StatusEnum",
    "SterilizationMethodEnum",
    "StrandType",
    "StrategicFrameworkEnum",
    "StructuralBiologyTechnique",
    "StudyPhaseEnum",
    "StudyPopulationEnum",
    "SubatomicParticleEnum",
    "SubsurfaceEnergyResourceType",
    "SubsurfaceFormationType",
    "SubsurfacePropertyType",
    "SubsurfaceStorageType",
    "SupplierRelationshipTypeEnum",
    "SupplyChainStrategyEnum",
    "SymptomSeverityEnum",
    "SynthesisMethodEnum",
    "SystemLifeCycleProcess15288",
    "TTestTypeEnum",
    "TailingCharacterizationType",
    "TaxonomicRank",
    "TechnologyReadinessLevel",
    "TemperatureUnitEnum",
    "TemporalAggregationEnum",
    "TestTailednessEnum",
    "TextCharset",
    "TextureEnum",
    "TherapeuticActionabilityEnum",
    "ThermalAnalysisMethodEnum",
    "ThermalConductivityEnum",
    "ThermalCyclerTypeEnum",
    "ThermalCyclingStepEnum",
    "ThermodynamicParameterEnum",
    "ThermodynamicPropertyPackage",
    "TimeOfDay",
    "TimePeriod",
    "TimeUnitEnum",
    "TimeZoneEnum",
    "TissuePreservationEnum",
    "ToxicityClassificationEnum",
    "ToxicologyAssayEnum",
    "TraditionalPigmentEnum",
    "TrafficLightColorEnum",
    "TrainingTypeEnum",
    "TransplantationTypeEnum",
    "TransuranicWasteCategoryEnum",
    "TrophicLevelEnum",
    "TumorBehavior",
    "TumorGrade",
    "TumorMorphology",
    "TumorTopography",
    "UNRegionEnum",
    "UNSpecializedAgencyEnum",
    "USDOENationalLaboratoryEnum",
    "USFederalFundingAgencyEnum",
    "USStateCodeEnum",
    "UnconventionalMineralResourceType",
    "UniProtSpeciesCode",
    "UnitOperationType",
    "UpdateFrequency",
    "UraniumEnrichmentLevelEnum",
    "UtilityType",
    "VaccinationPeriodicityEnum",
    "VaccinationStatusEnum",
    "VaccineCategoryEnum",
    "VaccineTypeEnum",
    "ValueSetStewardEnum",
    "VectorTypeEnum",
    "VendorCategoryEnum",
    "VerificationValidationProcessIEEE1012",
    "ViabilityEnum",
    "VideoFormatEnum",
    "ViralGenomeTypeEnum",
    "VisitProvenanceEnum",
    "VitalSignEnum",
    "VitalStatusEnum",
    "VitrificationMethod",
    "VolumeUnitEnum",
    "VolumetricFlowRateUnitEnum",
    "WasteDisposalMethodEnum",
    "WasteFacilityTypeEnum",
    "WasteHalfLifeCategoryEnum",
    "WasteHeatGenerationEnum",
    "WasteSourceEnum",
    "WaterContaminantEnum",
    "WaterQualityParameterType",
    "WaterResourceType",
    "WaterUseCategoryType",
    "WebColorEnum",
    "WellTypeEnum",
    "WindDirection",
    "WorkArrangementEnum",
    "WorkflowErrorHandlingEnum",
    "WorkflowOrchestrationTypeEnum",
    "WorkflowType",
    "X11ColorEnum",
    "XRaySource",
    "XenograftModelEnum",
    "ZebrafishChromosome",
]