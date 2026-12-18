"""Neo4j-compatible knowledge-graph schema & JSON exporter."""
CORE_NODES = [
    "Community", "Crop", "Variety", "SeedLot", "SeedBank", "SeedProducer",
    "SeedEnterprise", "YouthRole", "Skill", "Regulation", "Provision",
    "Evidence", "Intervention", "Indicator", "ClimateHazard",
    "StorageFacility", "QualityTest", "GrievanceChannel", "BenefitSharingAgreement",
]
CORE_RELATIONSHIPS = [
    "GROWS", "HAS_VARIETY", "PRODUCES_SEED", "STORES", "TESTED_BY",
    "HAS_QUALITY_RESULT", "AVAILABLE_IN", "SUITABLE_FOR", "DOCUMENTED_BY",
    "REGULATED_BY", "GOVERNED_BY", "DISTRIBUTES", "EMPLOYS", "REQUIRES_SKILL",
    "SUPPORTED_BY", "MEASURED_BY", "EXPOSED_TO",
    "HAS_GRIEVANCE_CHANNEL", "HAS_BENEFIT_SHARING", "HAS_FPIC_STATUS",
]
