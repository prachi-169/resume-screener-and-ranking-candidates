from models import JobDescription

JOBS = [

    JobDescription(
        title="ACCOUNTANT",
        description="""Looking for an ACCOUNTANT professional with experience in
        general ledger management, accounts payable/receivable, financial reporting,
        tax preparation, GAAP compliance, auditing, budgeting, and QuickBooks.""",
        required_skills=['general ledger', 'accounts payable', 'financial reporting',
                          'tax preparation', 'gaap compliance', 'auditing', 'budgeting',
                          'quickbooks', 'accounts reconciliation', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="ADVOCATE",
        description="""Looking for an ADVOCATE (legal) professional with experience in
        litigation, legal research, contract drafting, case law analysis, courtroom
        advocacy, and regulatory compliance.""",
        required_skills=['litigation', 'legal research', 'contract drafting',
                          'case law analysis', 'client counseling', 'courtroom advocacy',
                          'legal writing', 'regulatory compliance', 'negotiation',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="AGRICULTURE",
        description="""Looking for an AGRICULTURE professional with experience in
        crop management, soil testing, irrigation systems, farm equipment operation,
        and sustainable farming practices.""",
        required_skills=['crop management', 'soil testing', 'irrigation systems',
                          'farm equipment operation', 'pesticide application',
                          'livestock management', 'yield forecasting', 'agronomy',
                          'sustainable farming', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="APPAREL",
        description="""Looking for an APPAREL professional with experience in
        garment construction, textile sourcing, pattern making, fashion merchandising,
        and apparel production.""",
        required_skills=['garment construction', 'textile sourcing', 'pattern making',
                          'fashion merchandising', 'trend forecasting',
                          'quality inspection', 'apparel production', 'retail buying',
                          'fabric selection', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="ARTS",
        description="""Looking for an ARTS professional with experience in
        studio practice, portfolio development, exhibition curation, and
        creative direction.""",
        required_skills=['studio practice', 'portfolio development',
                          'exhibition curation', 'art history', 'sculpture techniques',
                          'printmaking', 'gallery representation', 'creative direction',
                          'mixed media', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="AUTOMOBILE",
        description="""Looking for an AUTOMOBILE professional with experience in
        vehicle diagnostics, engine repair, automotive assembly, and emissions
        testing.""",
        required_skills=['vehicle diagnostics', 'engine repair', 'automotive assembly',
                          'automotive quality inspection', 'automotive cad',
                          'parts supply chain', 'emissions testing',
                          'transmission repair', 'automotive manufacturing',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="AVIATION",
        description="""Looking for an AVIATION professional with experience in
        flight operations, aircraft maintenance, FAA regulations, and avionics
        systems.""",
        required_skills=['flight operations', 'aircraft maintenance',
                          'faa regulations', 'air traffic coordination',
                          'aviation safety protocols', 'preflight inspection',
                          'avionics systems', 'logbook management',
                          'ground operations', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="BANKING",
        description="""Looking for a BANKING professional with experience in
        loan underwriting, credit analysis, risk assessment, KYC compliance,
        and treasury operations.""",
        required_skills=['loan underwriting', 'credit analysis', 'risk assessment',
                          'kyc compliance', 'treasury operations', 'wire transfers',
                          'financial modeling', 'banking regulatory reporting',
                          'branch operations', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="BPO",
        description="""Looking for a BPO professional with experience in
        call center operations, customer escalation handling, SLA management,
        and workforce scheduling.""",
        required_skills=['call center operations', 'customer escalation handling',
                          'crm software', 'sla management', 'workforce scheduling',
                          'quality monitoring', 'outbound campaigns',
                          'ticketing systems', 'average handle time optimization',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="BUSINESS-DEVELOPMENT",
        description="""Looking for a BUSINESS DEVELOPMENT professional with experience in
        lead generation, partnership negotiation, pipeline management, and
        go-to-market strategy.""",
        required_skills=['lead generation', 'partnership negotiation',
                          'market expansion strategy', 'pipeline management',
                          'competitive analysis', 'go-to-market strategy',
                          'client acquisition', 'revenue forecasting', 'crm',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="CHEF",
        description="""Looking for a CHEF professional with experience in
        menu development, food safety certification, kitchen management, and
        culinary techniques.""",
        required_skills=['menu development', 'food safety certification',
                          'kitchen management', 'culinary techniques',
                          'inventory control', 'plating presentation',
                          'recipe costing', 'catering operations', 'line cooking',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="CONSTRUCTION",
        description="""Looking for a CONSTRUCTION professional with experience in
        blueprint reading, construction scheduling, OSHA compliance, and
        site supervision.""",
        required_skills=['blueprint reading', 'construction scheduling',
                          'osha compliance', 'site supervision',
                          'structural inspection', 'cost estimation',
                          'building codes', 'heavy equipment operation',
                          'subcontractor coordination', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="CONSULTANT",
        description="""Looking for a CONSULTANT professional with experience in
        stakeholder management, business process analysis, strategic
        recommendations, and change management.""",
        required_skills=['stakeholder management', 'business process analysis',
                          'strategic recommendations', 'client workshops',
                          'data-driven insights', 'swot analysis',
                          'change management', 'proposal writing',
                          'engagement delivery', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="DESIGNER",
        description="""Looking for a DESIGNER professional with experience in
        UI/UX design, wireframing, prototyping, typography, and design systems.""",
        required_skills=['ui/ux design', 'adobe creative suite', 'wireframing',
                          'prototyping', 'typography', 'visual branding',
                          'design systems', 'figma', 'user research',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="DIGITAL-MEDIA",
        description="""Looking for a DIGITAL MEDIA professional with experience in
        SEO optimization, content strategy, social media analytics, and
        digital advertising campaigns.""",
        required_skills=['seo optimization', 'content strategy',
                          'social media analytics', 'google analytics',
                          'digital advertising campaigns', 'video editing',
                          'email marketing', 'influencer outreach',
                          'marketing automation', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="ENGINEERING",
        description="""Looking for an ENGINEERING professional with experience in
        CAD design, AutoCAD, manufacturing processes, C++, and quality control
        testing.""",
        required_skills=['cad design', 'autocad', 'manufacturing processes',
                          'technical documentation', 'quality control testing',
                          'c++', 'blueprint interpretation', 'six sigma',
                          'prototyping', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="FINANCE",
        description="""Looking for a FINANCE professional with experience in
        financial modeling, valuation analysis, forecasting, and portfolio
        management.""",
        required_skills=['financial modeling', 'valuation analysis', 'forecasting',
                          'investment analysis', 'portfolio management',
                          'capital budgeting', 'financial statements analysis',
                          'financial risk management', 'excel modeling',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="FITNESS",
        description="""Looking for a FITNESS professional with experience in
        personal training certification, exercise programming, nutrition
        coaching, and group fitness instruction.""",
        required_skills=['personal training certification', 'exercise programming',
                          'nutrition coaching', 'group fitness instruction',
                          'injury prevention', 'fitness assessments',
                          'strength conditioning', 'wellness planning',
                          'gym equipment maintenance', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="HEALTHCARE",
        description="""Looking for a HEALTHCARE professional with experience in
        patient care, clinical documentation, HIPAA compliance, and
        medication administration.""",
        required_skills=['patient care', 'clinical documentation',
                          'hipaa compliance', 'medication administration',
                          'vital signs monitoring', 'ehr systems',
                          'nursing procedures', 'care coordination',
                          'infection control', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="HR",
        description="""Looking for an HR professional with experience in
        recruitment, onboarding, employee relations, and HRIS systems.""",
        required_skills=['recruitment', 'onboarding', 'employee relations',
                          'payroll administration', 'performance management',
                          'hris systems', 'benefits administration',
                          'labor law compliance', 'talent acquisition',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="INFORMATION-TECHNOLOGY",
        description="""Looking for an INFORMATION TECHNOLOGY professional with
        experience in SQL, networking, Linux, cloud infrastructure, and
        cybersecurity.""",
        required_skills=['sql', 'networking', 'linux', 'cloud infrastructure',
                          'cybersecurity', 'system administration',
                          'python scripting', 'database management', 'devops',
                          'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="PUBLIC-RELATIONS",
        description="""Looking for a PUBLIC RELATIONS professional with experience in
        media relations, press release writing, crisis communication, and
        brand messaging.""",
        required_skills=['media relations', 'press release writing',
                          'crisis communication', 'brand messaging',
                          'journalist outreach', 'reputation management',
                          'public speaking', 'media monitoring',
                          'event publicity', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="SALES",
        description="""Looking for a SALES professional with experience in
        prospecting, sales negotiation, quota attainment, and territory
        management.""",
        required_skills=['prospecting', 'sales negotiation', 'quota attainment',
                          'crm pipeline management', 'cold calling', 'upselling',
                          'closing techniques', 'territory management',
                          'sales forecasting', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

    JobDescription(
        title="TEACHER",
        description="""Looking for a TEACHER professional with experience in
        lesson planning, classroom management, curriculum development, and
        student assessment.""",
        required_skills=['lesson planning', 'classroom management',
                          'curriculum development', 'student assessment',
                          'differentiated instruction', 'iep compliance',
                          'parent communication', 'pedagogy',
                          'educational technology', 'communication'],
        min_experience_years=2,
        required_education_level="bachelor"
    ),

]