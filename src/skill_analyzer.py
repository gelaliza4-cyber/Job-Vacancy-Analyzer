import re


# Default skills organized by professional field
DEFAULT_SKILLS = {
    "IT & Software Development": [
        "Python", "SQL", "Java", "JavaScript", "TypeScript",
        "C++", "C#", "PHP", "Ruby", "Kotlin", "Swift",
        "Rust", "Dart", "HTML", "CSS", "Sass",
        "React", "Angular", "Vue", "Next.js", "Nuxt.js",
        "Node.js", "Express.js", "Django", "Flask",
        "FastAPI", "Spring Boot", "ASP.NET", ".NET",
        "Laravel", "Symfony", "Flutter", "React Native",
        "Git", "GitHub", "GitLab", "Docker", "Kubernetes",
        "AWS", "Microsoft Azure", "Google Cloud",
        "Terraform", "Ansible", "Jenkins", "GitHub Actions",
        "CI/CD", "REST API", "GraphQL", "PostgreSQL",
        "MySQL", "MongoDB", "SQLite", "Redis",
        "Selenium", "Playwright", "pytest", "JUnit",
        "Agile", "Scrum", "DevOps", "Linux",
        "Windows Server", "PowerShell", "Bash",
        "Microservices", "Unit Testing",
        "Integration Testing", "API Testing",
        "Object-Oriented Programming", "Design Patterns",
        "Software Architecture", "System Administration",
        "Active Directory", "VMware", "TCP/IP",
        "Network Administration", "OAuth", "JSON",
        "XML", "YAML", "WordPress", "Shopify"
    ],

    "Data Science & Analytics": [
        "Power BI", "Tableau", "Microsoft Excel",
        "Power Query", "DAX", "Pandas", "NumPy",
        "Matplotlib", "Seaborn", "Scikit-learn",
        "TensorFlow", "PyTorch", "Machine Learning",
        "Deep Learning", "Natural Language Processing",
        "Data Analysis", "Data Visualization",
        "Data Modeling", "Data Warehousing",
        "ETL", "ELT", "Data Cleaning",
        "Data Transformation", "Apache Spark",
        "Apache Kafka", "Hadoop", "Snowflake",
        "Databricks", "Google BigQuery", "Redshift",
        "Looker", "Looker Studio", "dbt",
        "Apache Airflow", "Statistical Analysis",
        "Business Intelligence", "Predictive Analytics",
        "Data Engineering", "Data Mining",
        "Data Governance", "Data Quality",
        "Data Pipelines", "Data Integration",
        "Exploratory Data Analysis", "A/B Testing",
        "Hypothesis Testing", "Regression Analysis",
        "Time Series Analysis", "SAS", "SPSS",
        "Stata", "Jupyter Notebook",
        "Dashboard Development", "KPI Reporting",
        "Data Storytelling", "Data Validation",
        "Feature Engineering", "Data Profiling"
    ],

    "Healthcare & Medical Laboratory": [
        "PCR", "qPCR", "RT-PCR", "ELISA",
        "HPLC", "GC-MS", "LC-MS", "NGS",
        "DNA Extraction", "RNA Extraction",
        "DNA Sequencing", "Flow Cytometry",
        "Microscopy", "Histology", "Cytology",
        "Microbiology", "Hematology",
        "Clinical Chemistry", "Immunology",
        "Molecular Biology", "Molecular Diagnostics",
        "Phlebotomy", "Blood Sampling",
        "Cell Culture", "Bacterial Culture",
        "Spectrophotometry", "Electrophoresis",
        "Centrifugation", "Sample Preparation",
        "Sample Processing", "Laboratory Safety",
        "Quality Control", "Quality Assurance",
        "ISO 15189", "ISO 17025", "GMP", "GLP",
        "LIMS", "Method Validation",
        "Instrument Calibration", "Western Blot",
        "FISH", "Immunohistochemistry",
        "MALDI-TOF", "Mass Spectrometry",
        "Chromatography", "Blood Banking",
        "Transfusion Medicine", "Serology",
        "Virology", "Parasitology", "Bacteriology",
        "Clinical Microbiology", "Histopathology",
        "Tissue Processing", "Microtomy",
        "Gram Staining", "Genotyping",
        "Sanger Sequencing", "Bioinformatics",
        "Clinical Trials", "Clinical Research",
        "Patient Monitoring", "Vital Signs",
        "Infection Control", "Sterilization",
        "Aseptic Technique", "Specimen Collection",
        "Specimen Handling", "ECG", "EMR", "EHR",
        "Medical Coding", "Patient Assessment"
    ],

    "Business & Administration": [
        "Microsoft Office", "Excel", "Word",
        "PowerPoint", "Outlook", "Microsoft Teams",
        "SharePoint", "SAP", "ERP", "CRM",
        "Salesforce", "Data Entry", "Bookkeeping",
        "Office Management", "Project Management",
        "Customer Relationship Management",
        "Business Analysis", "Process Improvement",
        "Document Management", "Inventory Management",
        "Procurement", "Supply Chain Management",
        "Order Processing", "Stakeholder Management",
        "Requirements Gathering", "Meeting Coordination",
        "Calendar Management", "Records Management",
        "Vendor Management", "Contract Management",
        "Operations Management", "Strategic Planning",
        "Business Development", "KPI Tracking",
        "Business Process Mapping", "Microsoft Project",
        "Jira", "Confluence", "Trello", "Asana",
        "Notion", "Monday.com"
    ],

    "Finance & Accounting": [
        "Financial Reporting", "Financial Analysis",
        "Budgeting", "Financial Forecasting",
        "Payroll", "Tax Preparation", "Auditing",
        "Accounts Payable", "Accounts Receivable",
        "Invoicing", "Financial Modeling",
        "Cost Accounting", "Management Accounting",
        "Financial Planning", "QuickBooks",
        "Xero", "Sage", "Bank Reconciliation",
        "VAT", "IFRS", "GAAP", "Corporate Finance",
        "Investment Analysis", "Portfolio Management",
        "Credit Analysis", "Cash Flow Management",
        "Treasury Management", "Internal Controls",
        "Financial Statements", "Balance Sheets",
        "Profit and Loss", "Variance Analysis",
        "SAP FI", "SAP CO", "Tax Compliance",
        "Financial Risk Assessment", "Cost Analysis",
        "Financial Auditing", "Budget Management"
    ],

    "Marketing & Digital Media": [
        "SEO", "SEM", "Google Analytics",
        "Google Ads", "Meta Ads", "Email Marketing",
        "Content Marketing", "Social Media Marketing",
        "Digital Marketing", "Copywriting",
        "Content Creation", "Market Research",
        "Brand Management", "Campaign Management",
        "Marketing Automation", "Mailchimp",
        "HubSpot", "Public Relations",
        "Community Management", "Affiliate Marketing",
        "E-commerce", "Google Search Console",
        "Google Tag Manager", "Influencer Marketing",
        "Content Strategy", "Marketing Strategy",
        "Customer Segmentation", "Lead Generation",
        "Conversion Rate Optimization", "PPC",
        "Marketing Analytics", "Newsletter Management",
        "Facebook Ads", "Instagram Marketing",
        "TikTok Marketing", "LinkedIn Marketing",
        "Pinterest Marketing", "Media Planning",
        "Press Releases", "Hootsuite", "Buffer",
        "Klaviyo", "Google Merchant Center"
    ],

    "Design & Creative": [
        "Adobe Photoshop", "Adobe Illustrator",
        "Adobe InDesign", "Figma", "Adobe XD",
        "Canva", "Blender", "SketchUp",
        "Graphic Design", "UI Design", "UX Design",
        "Web Design", "Prototyping", "Wireframing",
        "Video Editing", "Adobe Premiere Pro",
        "Adobe After Effects", "Photography",
        "Animation", "3D Modeling", "Typography",
        "Brand Identity", "Adobe Lightroom",
        "User Research", "Usability Testing",
        "Interaction Design", "Visual Design",
        "Product Design", "Motion Graphics",
        "Illustration", "Logo Design",
        "Layout Design", "Print Design",
        "Packaging Design", "Design Systems",
        "Responsive Design", "Storyboarding",
        "Video Production", "Photo Editing",
        "3D Rendering", "Cinema 4D", "Autodesk Maya",
        "Creative Direction", "Art Direction",
        "Adobe Creative Cloud"
    ],

    "Hospitality & Retail": [
        "Customer Service", "POS Systems",
        "Cash Handling", "Inventory Management",
        "Stock Management", "Visual Merchandising",
        "Upselling", "Food Safety", "HACCP",
        "Food Preparation", "Food Handling",
        "Housekeeping", "Front Desk Operations",
        "Reservation Management", "Complaint Handling",
        "Order Taking", "Retail Operations",
        "Cash Reconciliation", "Stock Replenishment",
        "Shelf Stocking", "Retail Sales",
        "Product Display", "Store Management",
        "Hospitality Management", "Hotel Management",
        "Restaurant Management", "Food Service",
        "Table Service", "Barista Skills",
        "Food Hygiene", "Kitchen Operations",
        "Menu Planning", "Guest Relations",
        "Booking Management", "Loss Prevention",
        "Customer Support", "Sales Targets",
        "Event Catering", "Hotel Reservations"
    ],

    "Engineering & Manufacturing": [
        "AutoCAD", "SolidWorks", "MATLAB",
        "PLC Programming", "SCADA", "CAD", "CAM",
        "CNC Programming", "Mechanical Engineering",
        "Electrical Engineering", "Process Engineering",
        "Industrial Automation", "Robotics",
        "Lean Manufacturing", "Six Sigma",
        "Quality Inspection", "Preventive Maintenance",
        "Technical Drawing", "ISO 9001",
        "Production Planning", "Welding",
        "Industrial Engineering", "Mechatronics",
        "Embedded Systems", "PCB Design",
        "Circuit Design", "Control Systems",
        "ANSYS", "Simulink", "Finite Element Analysis",
        "Computational Fluid Dynamics",
        "Root Cause Analysis", "Failure Analysis",
        "Maintenance Planning", "Process Optimization",
        "Continuous Improvement", "Kaizen",
        "Statistical Process Control",
        "Quality Management Systems",
        "Electrical Installation", "Hydraulics",
        "Pneumatics", "Technical Documentation"
    ],

    "Human Resources": [
        "Recruitment", "Talent Acquisition",
        "Onboarding", "Employee Relations",
        "Performance Management",
        "Training and Development",
        "HR Administration", "Payroll", "HRIS",
        "Workforce Planning", "Conflict Resolution",
        "Employment Law", "Candidate Screening",
        "Employee Engagement", "HR Analytics",
        "Compensation and Benefits",
        "Talent Management", "Succession Planning",
        "Employee Retention", "Performance Reviews",
        "Job Evaluation", "Applicant Tracking Systems",
        "Workday", "BambooHR", "Personio",
        "HR Compliance", "Labor Relations",
        "Workforce Management", "Training Coordination",
        "Organizational Development",
        "Employee Development", "HR Reporting",
        "Employee Benefits Administration"
    ],

    "Education & Training": [
        "Lesson Planning", "Curriculum Development",
        "Classroom Management", "Student Assessment",
        "Educational Technology", "E-learning",
        "Moodle", "Blackboard", "Canvas LMS",
        "Instructional Design", "Special Education",
        "Tutoring", "Pedagogy",
        "Learning Management Systems",
        "Educational Research", "Academic Writing",
        "Student Counseling", "Training Delivery",
        "Learning Materials Development",
        "Online Teaching", "Course Development",
        "Exam Preparation", "Differentiated Instruction",
        "Learning Evaluation", "Educational Assessment",
        "Educational Psychology", "Learning Analytics",
        "Assessment Design", "Teaching Methods",
        "Classroom Technology", "Student Engagement"
    ],

    "Legal & Compliance": [
        "Legal Research", "Contract Drafting",
        "Contract Management", "GDPR",
        "Data Protection", "Regulatory Compliance",
        "Corporate Law", "Employment Law",
        "Intellectual Property", "Litigation",
        "Legal Documentation", "Due Diligence",
        "Compliance Monitoring", "Policy Development",
        "Legal Writing", "Document Review",
        "Privacy Law", "Anti-Money Laundering",
        "KYC", "Regulatory Reporting",
        "Contract Negotiation", "Corporate Governance",
        "Contract Review", "Legal Analysis",
        "Case Management", "Regulatory Affairs",
        "Compliance Auditing", "Privacy Compliance",
        "Data Privacy", "Legal Risk Management",
        "Know Your Customer", "AML",
        "Legal Drafting", "Legal Administration"
    ],

    "Construction & Architecture": [
        "BIM", "Revit", "AutoCAD", "ArchiCAD",
        "SketchUp", "Construction Management",
        "Site Management", "Quantity Surveying",
        "Building Regulations", "Structural Engineering",
        "Construction Planning", "Cost Estimation",
        "Project Scheduling", "Building Design",
        "Technical Drawing", "Civil Engineering",
        "Land Surveying", "Building Inspection",
        "Construction Safety", "HVAC", "Plumbing",
        "Electrical Installation", "Building Maintenance",
        "Sustainable Construction", "Energy Efficiency",
        "Building Information Modeling",
        "Construction Estimating", "Site Supervision",
        "Architectural Design", "Floor Plans",
        "Building Codes", "Construction Materials",
        "Concrete Work", "Masonry", "Carpentry",
        "Roofing", "Building Renovation",
        "Property Maintenance", "Safety Inspections",
        "Primavera P6"
    ],

    "Logistics & Transportation": [
        "Warehouse Management", "Warehouse Operations",
        "Supply Chain Management", "Freight Forwarding",
        "Inventory Control", "Transportation Planning",
        "Route Optimization", "Fleet Management",
        "Customs Clearance", "Import and Export",
        "Shipping Documentation", "Order Fulfillment",
        "Distribution Management", "Demand Planning",
        "Procurement", "Stock Replenishment",
        "Forklift Operation", "WMS",
        "Logistics Coordination", "Delivery Scheduling",
        "Shipment Tracking", "Cold Chain Logistics",
        "Transport Management Systems",
        "Inventory Tracking", "Order Picking",
        "Dispatching", "Cargo Handling",
        "Freight Management", "Distribution Planning",
        "Supply Chain Optimization",
        "Customs Documentation", "Fleet Operations",
        "Warehouse Safety", "SAP WM", "SAP EWM"
    ],

    "Beauty & Wellness": [
        "Skincare", "Facial Treatments",
        "Chemical Peels", "Microdermabrasion",
        "Microneedling", "Hair Coloring",
        "Hair Styling", "Hair Cutting",
        "Hair Extensions", "Nail Technology",
        "Manicure", "Pedicure", "Gel Nails",
        "Nail Art", "Lash Extensions", "Lash Lifting",
        "Brow Lamination", "Eyebrow Threading",
        "Waxing", "Makeup Application",
        "Massage Therapy", "Cosmetology",
        "Aromatherapy", "Salon Management",
        "Hairdressing", "Scalp Treatments",
        "Laser Hair Removal", "Electrolysis",
        "Eyebrow Shaping", "Eyebrow Tinting",
        "Eyelash Tinting", "Acrylic Nails",
        "Gel Polish", "Skin Analysis",
        "Facial Massage", "Spa Treatments",
        "Beauty Consultation", "Salon Hygiene",
        "Client Consultation"
    ],

    "Science & Research": [
        "Scientific Research", "Research Methods",
        "Experimental Design", "Data Collection",
        "Laboratory Research", "Scientific Writing",
        "Literature Review", "Research Ethics",
        "Statistical Testing", "Scientific Analysis",
        "Research Data Management", "Grant Writing",
        "Scientific Publications", "Peer Review",
        "Scientific Computing", "Method Development",
        "Method Validation", "Analytical Chemistry",
        "Organic Chemistry", "Inorganic Chemistry",
        "Biochemistry", "Biotechnology", "Genetics",
        "Genomics", "Proteomics", "Cell Biology",
        "Molecular Genetics", "Environmental Science",
        "Toxicology", "Pharmacology", "Biostatistics",
        "Good Clinical Practice", "GCP",
        "Research Documentation", "Research Reporting"
    ],

    "Agriculture & Environment": [
        "Crop Management", "Soil Analysis",
        "Soil Testing", "Irrigation Management",
        "Pest Management", "Agricultural Machinery",
        "Plant Science", "Crop Protection",
        "Greenhouse Management", "Horticulture",
        "Animal Husbandry", "Livestock Management",
        "Sustainable Agriculture", "Organic Farming",
        "Environmental Monitoring",
        "Environmental Assessment",
        "Environmental Auditing", "Waste Management",
        "Water Quality Testing", "Air Quality Monitoring",
        "Carbon Accounting", "Environmental Compliance",
        "Environmental Management Systems",
        "ISO 14001", "Renewable Energy",
        "Energy Management", "Biodiversity Monitoring",
        "GIS", "Geographic Information Systems",
        "Environmental Reporting", "Climate Risk Assessment"
    ],

    "Sales & Customer Relations": [
        "B2B Sales", "B2C Sales", "Account Management",
        "Key Account Management", "Lead Generation",
        "Sales Prospecting", "Cold Calling",
        "Sales Negotiation", "Sales Presentations",
        "Customer Retention", "Customer Acquisition",
        "Sales Forecasting", "Pipeline Management",
        "Salesforce", "HubSpot", "CRM",
        "Sales Strategy", "Territory Management",
        "Business Development", "Customer Support",
        "Client Relationship Management",
        "Customer Success", "Customer Onboarding",
        "Upselling", "Cross-selling", "Sales Reporting",
        "Sales Analytics", "Product Demonstrations",
        "Customer Needs Analysis", "After-sales Support",
        "Sales Operations"
    ],

    "Public Services & Social Care": [
        "Social Work", "Case Management",
        "Community Outreach", "Public Administration",
        "Public Policy", "Policy Analysis",
        "Social Services", "Crisis Intervention",
        "Disability Support", "Elderly Care",
        "Childcare", "Youth Work",
        "Community Development", "Family Support",
        "Care Planning", "Patient Advocacy",
        "Safeguarding", "Needs Assessment",
        "Support Planning", "Community Engagement",
        "Public Health", "Health Promotion",
        "Social Care", "Mental Health Support",
        "Counseling", "Crisis Management",
        "Social Casework"
    ],

    "Security & Safety": [
        "Cybersecurity", "Information Security",
        "Network Security", "Physical Security",
        "Security Monitoring", "Access Control",
        "Incident Response", "Threat Analysis",
        "Vulnerability Assessment",
        "Penetration Testing", "Security Auditing",
        "Security Operations", "SIEM",
        "Firewall Management",
        "Identity and Access Management",
        "Security Awareness", "Emergency Response",
        "First Aid", "Fire Safety",
        "Workplace Safety",
        "Occupational Health and Safety",
        "Incident Reporting", "CCTV Monitoring",
        "Emergency Planning", "Safety Compliance",
        "Hazard Identification", "Business Continuity",
        "Disaster Recovery", "ISO 27001",
        "NIST", "OWASP", "Zero Trust",
        "Security Risk Assessment"
    ]
}


# Alternative names for predefined skills
SKILL_ALIASES = {
    "Microsoft Excel": ["Excel", "MS Excel"],
    "Microsoft Azure": ["Azure"],
    "JavaScript": ["JS"],
    "TypeScript": ["TS"],
    "Power BI": ["Microsoft Power BI"],
    "Adobe Photoshop": ["Photoshop"],
    "Adobe Illustrator": ["Illustrator"],
    "Adobe InDesign": ["InDesign"],
    "Adobe Premiere Pro": ["Premiere Pro"],
    "Adobe After Effects": ["After Effects"],
    "Google BigQuery": ["BigQuery"],
    "SEO": ["Search Engine Optimization"],
    "SEM": ["Search Engine Marketing"]
}



# Detect skills mentioned in a job description
def detect_skills(description, custom_skills=None):
    found_skills = []
    recognized_skills = set()

    # Collect all predefined skills
    for skills in DEFAULT_SKILLS.values():
        recognized_skills.update(skills)

    # Remove alternative names listed as separate skills
    for alternatives in SKILL_ALIASES.values():
        for alternative in alternatives:
            recognized_skills.discard(alternative)

    # Include custom recognized skills
    if custom_skills:
        recognized_skills.update(custom_skills)

    # Build a list of skill names and their alternatives
    skill_names = []

    for skill in recognized_skills:
        names_to_check = [skill] + SKILL_ALIASES.get(skill, [])

        for name in names_to_check:
            skill_names.append((name, skill))

    # Check longer names first
    skill_names.sort(key=lambda item: len(item[0]), reverse=True)

    # Remember which parts of the description have been matched
    matched_positions = []

    for name, skill in skill_names:
        pattern = r"(?<!\w)" + re.escape(name) + r"(?!\w)"

        for match in re.finditer(pattern, description, re.IGNORECASE):
            start, end = match.span()

            # Check whether this text overlaps an existing match
            overlaps = any(
                start < existing_end and end > existing_start
                for existing_start, existing_end in matched_positions
            )

            if not overlaps:
                if skill not in found_skills:
                    found_skills.append(skill)

                matched_positions.append((start, end))

    return sorted(found_skills)


# Compare required skills with the user's own skills
def compare_skills(required_skills, my_skills):
    matching_skills = []
    missing_skills = []

    # Convert alternative skill names to their standard names
    def standardize_skill(skill_name):
        skill_name = skill_name.strip()

        for standard_name, alternatives in SKILL_ALIASES.items():
            all_names = [standard_name] + alternatives

            for name in all_names:
                if skill_name.lower() == name.lower():
                    return standard_name

        return skill_name

    # Standardize the user's personal skills
    standardized_my_skills = {
        standardize_skill(skill).lower()
        for skill in my_skills
    }

    # Compare the required skills with the user's skills
    for skill in required_skills:
        standardized_skill = standardize_skill(skill)

        if standardized_skill.lower() in standardized_my_skills:
            matching_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Calculate matching percentage
    total_required = len(required_skills)

    if total_required > 0:
        match_percentage = (
            len(matching_skills) / total_required
        ) * 100
    else:
        match_percentage = 0

    return matching_skills, missing_skills, match_percentage


# Count how often each skill appears in job vacancies
def count_skill_frequency(vacancies, custom_skills=None):
    skill_counts = {}

    # Go through each vacancy
    for vacancy in vacancies:
        description = vacancy[3]

        # Detect predefined and custom skills
        detected_skills = detect_skills(
            description,
            custom_skills
        )

        # Count each detected skill
        for skill in detected_skills:
            if skill in skill_counts:
                skill_counts[skill] += 1
            else:
                skill_counts[skill] = 1

    return skill_counts




def create_skill_chart(skill_counts):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MaxNLocator

    # Sort skills from most frequent to least frequent
    sorted_skills = sorted(
        skill_counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    # Include all detected skills
    skills = [item[0] for item in sorted_skills]
    counts = [item[1] for item in sorted_skills]

    # Increase chart height based on the number of skills
    chart_height = max(5, len(skills) * 0.4)

    # Create the figure
    fig, ax = plt.subplots(figsize=(7, chart_height))

    # Match the application's background
    fig.patch.set_facecolor("#F5F7FA")
    ax.set_facecolor("#F5F7FA")

    # Use navy-blue text
    ax.tick_params(axis="both", colors="#193653")
    ax.xaxis.label.set_color("#193653")
    ax.title.set_color("#193653")

    # Create horizontal bars with the application's blue color
    ax.barh(
        skills,
        counts,
        color="#24558A"
    )

    # Put the most frequent skill at the top
    ax.invert_yaxis()

    # Add the chart title and axis label
    ax.set_title("Required Skills Across Vacancies", pad=15)
    ax.set_xlabel("Number of Vacancies")

    # Display whole numbers on the frequency axis
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))

    # Add subtle gridlines to make values easier to compare
    ax.grid(
        axis="x",
        color="#DCE5EE",
        linestyle="--",
        linewidth=0.7
    )

    # Keep the bars in front of the gridlines
    ax.set_axisbelow(True)

    # Add space for long skill names
    fig.subplots_adjust(
        left=0.38,
        right=0.95,
        top=0.90,
        bottom=0.12
    )

    return fig








