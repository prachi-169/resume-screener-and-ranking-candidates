"""
Central configuration for the Resume Screener backend.
Keep tunable values here so scorer.py / embeddings.py / extractor.py
don't have magic numbers scattered through them.
"""

from pathlib import Path

# ---------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLE_RESUME_DIR = BASE_DIR / "sample_resumes"
SAMPLE_DATA_DIR = BASE_DIR / "sample_data"

# ---------------------------------------------------------------------
# NLP / Embedding models
# ---------------------------------------------------------------------
SPACY_MODEL = "en_core_web_sm"
SENTENCE_TRANSFORMER_MODEL = "all-MiniLM-L6-v2"

# ---------------------------------------------------------------------
# Scoring weights (must sum to 1.0)
# ---------------------------------------------------------------------
SCORE_WEIGHTS = {
    "semantic_similarity": 0.45,
    "skills_match": 0.35,
    "experience_match": 0.15,
    "education_match": 0.05,
}

assert abs(sum(SCORE_WEIGHTS.values()) - 1.0) < 1e-6, "SCORE_WEIGHTS must sum to 1.0"

# ---------------------------------------------------------------------
# Skill dictionary (seed list — extend with your own dataset's skills,
# or swap this out for a real taxonomy like ESCO/O*NET later)
# ---------------------------------------------------------------------
KNOWN_SKILLS = [
    "python", "java", "c++", "c#", "javascript", "typescript", "sql", "r",
    "go", "rust", "scala", "matlab",
    "fastapi", "flask", "django", "spring", "node.js", "react", "angular",
    "vue", "streamlit",
    "pandas", "numpy", "scikit-learn", "sklearn", "pytorch", "tensorflow",
    "keras", "spacy", "nltk", "opencv", "huggingface", "transformers",
    "sentence-transformers",
    "docker", "kubernetes", "aws", "azure", "gcp", "terraform", "ci/cd",
    "git", "linux",
    "postgresql", "mysql", "mongodb", "redis", "pgvector", "elasticsearch",
    "machine learning", "deep learning", "nlp", "natural language processing",
    "computer vision", "data analysis", "data science", "ocr",
    "rest api", "microservices", "agile", "scrum",
]
KNOWN_SKILLS += [
    # IT
    "html", "css", "bootstrap", "jquery", "php", "laravel",
    "firebase", "networking", "cloud computing", "software development",
    "api", "oop",

    # HR
    "recruitment", "talent acquisition", "payroll", "employee engagement",
    "performance management", "communication", "leadership",

    # Finance / Banking
    "finance", "accounting", "taxation", "budgeting", "auditing",
    "tally", "excel", "financial analysis", "risk management",

    # Marketing
    "seo", "sem", "digital marketing", "content marketing",
    "social media marketing", "google analytics",

    # Sales
    "sales", "crm", "customer service", "negotiation",
    "business development",

    # Mechanical
    "autocad", "solidworks", "manufacturing", "cad",
    "catia", "ansys",

    # Civil
    "staad pro", "revit", "construction management",

    # Healthcare
    "patient care", "clinical research", "medical coding",
    "nursing", "pharmacy",

    # General
    "project management", "problem solving", "teamwork",
    "presentation", "communication"
]
KNOWN_SKILLS += [
    # Accounting
    "general ledger", "accounts payable", "financial reporting",
    "tax preparation", "gaap compliance", "quickbooks",
    "accounts reconciliation",

    # Legal / Advocate
    "litigation", "legal research", "contract drafting",
    "case law analysis", "client counseling", "courtroom advocacy",
    "legal writing", "regulatory compliance",

    # Agriculture
    "crop management", "soil testing", "irrigation systems",
    "farm equipment operation", "pesticide application",
    "livestock management", "yield forecasting", "agronomy",
    "sustainable farming",

    # Apparel
    "garment construction", "textile sourcing", "pattern making",
    "fashion merchandising", "trend forecasting", "quality inspection",
    "apparel production", "retail buying", "fabric selection",

    # Arts
    "studio practice", "portfolio development", "exhibition curation",
    "art history", "sculpture techniques", "printmaking",
    "gallery representation", "creative direction", "mixed media",

    # Automobile
    "vehicle diagnostics", "engine repair", "automotive assembly",
    "automotive quality inspection", "automotive cad",
    "parts supply chain", "emissions testing", "transmission repair",
    "automotive manufacturing",

    # Aviation
    "flight operations", "aircraft maintenance", "faa regulations",
    "air traffic coordination", "aviation safety protocols",
    "preflight inspection", "avionics systems", "logbook management",
    "ground operations",

    # Banking
    "loan underwriting", "credit analysis", "risk assessment",
    "kyc compliance", "treasury operations", "wire transfers",
    "financial modeling", "banking regulatory reporting",
    "branch operations",

    # BPO
    "call center operations", "customer escalation handling",
    "crm software", "sla management", "workforce scheduling",
    "quality monitoring", "outbound campaigns", "ticketing systems",
    "average handle time optimization",

    # Business Development
    "lead generation", "partnership negotiation",
    "market expansion strategy", "pipeline management",
    "competitive analysis", "go-to-market strategy",
    "client acquisition", "revenue forecasting",

    # Chef
    "menu development", "food safety certification",
    "kitchen management", "culinary techniques", "inventory control",
    "plating presentation", "recipe costing", "catering operations",
    "line cooking",

    # Construction
    "blueprint reading", "construction scheduling", "osha compliance",
    "site supervision", "structural inspection", "cost estimation",
    "building codes", "heavy equipment operation",
    "subcontractor coordination",

    # Consultant
    "stakeholder management", "business process analysis",
    "strategic recommendations", "client workshops",
    "data-driven insights", "swot analysis", "change management",
    "proposal writing", "engagement delivery",

    # Designer
    "ui/ux design", "adobe creative suite", "wireframing",
    "prototyping", "typography", "visual branding", "design systems",
    "figma", "user research",

    # Digital Media
    "seo optimization", "content strategy", "social media analytics",
    "digital advertising campaigns", "video editing", "email marketing",
    "influencer outreach", "marketing automation",

    # Engineering
    "cad design", "manufacturing processes", "technical documentation",
    "quality control testing", "blueprint interpretation", "six sigma",

    # Finance
    "valuation analysis", "forecasting", "investment analysis",
    "portfolio management", "capital budgeting",
    "financial statements analysis", "financial risk management",
    "excel modeling",

    # Fitness
    "personal training certification", "exercise programming",
    "nutrition coaching", "group fitness instruction",
    "injury prevention", "fitness assessments",
    "strength conditioning", "wellness planning",
    "gym equipment maintenance",

    # Healthcare
    "clinical documentation", "hipaa compliance",
    "medication administration", "vital signs monitoring",
    "ehr systems", "nursing procedures", "care coordination",
    "infection control",

    # HR
    "onboarding", "employee relations", "payroll administration",
    "hris systems", "benefits administration", "labor law compliance",

    # IT
    "cloud infrastructure", "cybersecurity", "system administration",
    "python scripting", "database management", "devops",

    # Public Relations
    "media relations", "press release writing", "crisis communication",
    "brand messaging", "journalist outreach", "reputation management",
    "public speaking", "media monitoring", "event publicity",

    # Sales
    "prospecting", "sales negotiation", "quota attainment",
    "crm pipeline management", "cold calling", "upselling",
    "closing techniques", "territory management", "sales forecasting",

    # Teacher
    "lesson planning", "classroom management", "curriculum development",
    "student assessment", "differentiated instruction",
    "iep compliance", "parent communication", "pedagogy",
    "educational technology",
]

# Degree keywords used for the (very simple) education-match heuristic
DEGREE_LEVELS = {
    "phd": 4, "doctorate": 4,
    "master": 3, "msc": 3, "m.s.": 3, "mtech": 3, "mba": 3,
    "bachelor": 2, "bsc": 2, "b.s.": 2, "btech": 2, "b.e.": 2,
    "diploma": 1, "associate": 1,
}

# Max years of experience the experience-match heuristic will credit
EXPERIENCE_CAP_YEARS = 15
