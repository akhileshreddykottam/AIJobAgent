"""Sample descriptions and responsibilities, keyed by job title (illustrative only)."""

import re

_DETAILS = {
    "Store Assistant": (
        "Help customers find products, keep the shop floor tidy and run the till.",
        ["Greet and assist customers", "Restock shelves and arrange displays", "Operate the cash register"],
    ),
    "Cafe Worker": (
        "Prepare drinks and baked goods and give guests a warm cafe experience.",
        ["Make coffee and other drinks", "Prepare and display baked goods", "Keep the cafe clean and stocked"],
    ),
    "Restaurant Worker": (
        "Support the kitchen and dining room so guests enjoy their meals.",
        ["Prepare ingredients and dishes", "Serve guests and clear tables", "Follow food hygiene routines"],
    ),
    "Coding": (
        "Write and maintain code for the company's software products.",
        ["Implement features from requirements", "Fix bugs and review code", "Document your work"],
    ),
    "Data Analyst": (
        "Turn data into insights that help teams make better decisions.",
        ["Clean and analyse datasets", "Build reports and dashboards", "Present findings to stakeholders"],
    ),
    "Frontend Developer": (
        "Build responsive, user-friendly web interfaces.",
        ["Develop UI components", "Ensure accessibility and cross-browser support", "Work with designers and backend developers"],
    ),
    "IT Support Technician": (
        "Help colleagues keep their computers, accounts and networks working.",
        ["Resolve hardware and software issues", "Set up user accounts and devices", "Log and follow up support tickets"],
    ),
    "Cybersecurity Analyst": (
        "Protect systems and data by finding and reducing security risks.",
        ["Monitor systems for threats", "Investigate security incidents", "Recommend security improvements"],
    ),
    "UX Designer": (
        "Design intuitive digital experiences based on user needs.",
        ["Research users and run usability tests", "Create wireframes and prototypes", "Collaborate with developers"],
    ),
    "DevOps Engineer": (
        "Keep software delivery and cloud infrastructure fast and reliable.",
        ["Maintain CI/CD pipelines", "Manage cloud infrastructure", "Monitor and improve system reliability"],
    ),
    "Nurse": (
        "Provide everyday patient care in a community health setting.",
        ["Assess and monitor patients", "Administer medication and treatments", "Keep accurate patient records"],
    ),
    "Medical Secretary": (
        "Handle administration so the medical team can focus on patients.",
        ["Schedule appointments", "Prepare and manage patient records", "Answer calls and greet patients"],
    ),
    "Physiotherapist": (
        "Help patients recover movement and manage pain through therapy.",
        ["Assess patient mobility", "Plan and deliver treatment programmes", "Track and report progress"],
    ),
    "Care Assistant": (
        "Support people with daily living in a respectful and caring way.",
        ["Assist with personal care and meals", "Support daily activities", "Report changes in wellbeing"],
    ),
    "Dentist": (
        "Diagnose and treat dental problems and promote oral health.",
        ["Examine patients and diagnose conditions", "Perform dental treatments", "Advise on preventive care"],
    ),
    "Pharmacist": (
        "Dispense medication safely and advise patients on its use.",
        ["Check and dispense prescriptions", "Advise on medication and side effects", "Manage pharmacy stock"],
    ),
    "Primary School Teacher": (
        "Plan and deliver engaging lessons for primary school pupils.",
        ["Prepare lessons and materials", "Assess pupil progress", "Communicate with parents"],
    ),
    "Preschool Assistant": (
        "Support young children's play, learning and care.",
        ["Supervise play and activities", "Help with meals and routines", "Support teachers with learning activities"],
    ),
    "Teaching Assistant": (
        "Support teachers and give pupils extra help in the classroom.",
        ["Assist pupils individually or in groups", "Prepare classroom resources", "Help maintain a positive learning environment"],
    ),
    "English Tutor": (
        "Help learners improve their English speaking, reading and writing.",
        ["Plan and teach lessons", "Give feedback on progress", "Adapt materials to each learner"],
    ),
    "Electrician": (
        "Install, maintain and repair electrical systems safely.",
        ["Install wiring and fixtures", "Test and troubleshoot faults", "Follow electrical safety regulations"],
    ),
    "Carpenter": (
        "Build and repair wooden structures and fittings.",
        ["Read plans and measure materials", "Cut, shape and assemble wood", "Install doors, frames and furniture"],
    ),
    "Plumber": (
        "Install and repair water, drainage and heating systems.",
        ["Fit pipes and fixtures", "Diagnose and fix leaks", "Follow safety and building standards"],
    ),
    "Auto Mechanic": (
        "Diagnose, service and repair cars and light vehicles.",
        ["Perform inspections and servicing", "Diagnose mechanical faults", "Replace parts and test vehicles"],
    ),
    "HVAC Technician": (
        "Install and maintain heating, ventilation and cooling systems.",
        ["Install HVAC equipment", "Perform maintenance and repairs", "Test system performance"],
    ),
    "Painter": (
        "Prepare surfaces and apply paint for a clean, lasting finish.",
        ["Prepare and protect surfaces", "Apply paint and coatings", "Clean up and inspect the finished work"],
    ),
    "Accountant": (
        "Keep accurate financial records and support sound financial decisions.",
        ["Prepare accounts and reports", "Handle bookkeeping and reconciliations", "Support tax and audit work"],
    ),
    "HR Coordinator": (
        "Support recruitment, onboarding and employee administration.",
        ["Coordinate hiring processes", "Maintain employee records", "Support onboarding and HR queries"],
    ),
    "Project Coordinator": (
        "Keep projects organised, on schedule and well communicated.",
        ["Track tasks and deadlines", "Coordinate teams and stakeholders", "Prepare status reports"],
    ),
    "Office Administrator": (
        "Keep the office running smoothly day to day.",
        ["Answer calls and emails", "Manage schedules and supplies", "Prepare documents and files"],
    ),
    "Sales Representative": (
        "Build customer relationships and sell the company's products or services.",
        ["Find and contact prospects", "Present offers to customers", "Close deals and follow up"],
    ),
    "Warehouse Operator": (
        "Receive, store and prepare goods for dispatch.",
        ["Pick, pack and load orders", "Operate warehouse equipment safely", "Keep stock records accurate"],
    ),
    "Delivery Driver": (
        "Deliver goods to customers safely and on time.",
        ["Load and secure packages", "Follow delivery routes", "Obtain delivery confirmations"],
    ),
    "Logistics Coordinator": (
        "Plan and track the movement of goods through the supply chain.",
        ["Schedule shipments", "Liaise with carriers and suppliers", "Resolve delivery issues"],
    ),
    "Retail Team Lead": (
        "Lead a retail team to deliver great service and meet store goals.",
        ["Schedule and guide staff", "Handle escalated customer issues", "Monitor sales and stock levels"],
    ),
    "Hotel Receptionist": (
        "Welcome guests and manage bookings at the front desk.",
        ["Check guests in and out", "Handle reservations and enquiries", "Coordinate with housekeeping"],
    ),
    "Chef": (
        "Create and prepare high-quality dishes in a busy kitchen.",
        ["Prepare and cook menu items", "Maintain food safety standards", "Manage ingredients and stock"],
    ),
    "Barista": (
        "Craft quality coffee and provide friendly service.",
        ["Prepare espresso-based drinks", "Take orders and handle payments", "Keep the bar clean and equipment maintained"],
    ),
    "Event Coordinator": (
        "Plan and run events from first idea to final wrap-up.",
        ["Organise venues and suppliers", "Manage schedules and budgets", "Coordinate staff on event days"],
    ),
    "Graphic Designer": (
        "Create visual designs for print and digital use.",
        ["Design layouts, logos and graphics", "Adapt designs to client feedback", "Prepare files for publishing"],
    ),
    "Digital Marketing Specialist": (
        "Grow the brand's online presence and reach.",
        ["Plan and run online campaigns", "Analyse traffic and engagement", "Manage social media and email content"],
    ),
    "Content Writer": (
        "Write clear, engaging content for web and print.",
        ["Research and write articles", "Edit and proofread copy", "Follow brand voice and SEO guidelines"],
    ),
    "Photographer": (
        "Capture and edit photos for clients and campaigns.",
        ["Plan and run photo shoots", "Edit and retouch images", "Deliver final images to clients"],
    ),
    "Civil Engineer": (
        "Design and oversee infrastructure such as roads, bridges and drainage.",
        ["Prepare designs and calculations", "Assess sites and materials", "Supervise construction quality"],
    ),
    "Mechanical Engineer": (
        "Design, test and improve mechanical systems and products.",
        ["Create CAD models and drawings", "Test prototypes", "Improve efficiency and safety"],
    ),
    "Lab Technician": (
        "Run tests and keep the laboratory working accurately and safely.",
        ["Prepare samples and run tests", "Record and report results", "Maintain lab equipment and supplies"],
    ),
    "Environmental Consultant": (
        "Advise organisations on reducing their environmental impact.",
        ["Carry out environmental assessments", "Write reports and recommendations", "Advise on regulations and compliance"],
    ),
    "Gardener": (
        "Care for gardens and green spaces throughout the year.",
        ["Plant, prune and water", "Mow lawns and control weeds", "Maintain tools and equipment"],
    ),
    "Security Guard": (
        "Keep people, property and premises safe.",
        ["Patrol and monitor the site", "Control access and check visitors", "Report and respond to incidents"],
    ),
    "Cleaner": (
        "Keep buildings clean, hygienic and welcoming.",
        ["Clean floors, surfaces and restrooms", "Handle waste and supplies", "Follow cleaning and safety routines"],
    ),
    "Customer Support Agent": (
        "Help customers solve problems and get the most from the service.",
        ["Answer calls, chats and emails", "Troubleshoot and resolve issues", "Document customer interactions"],
    ),
    "Fitness Instructor": (
        "Motivate and guide people to reach their fitness goals.",
        ["Lead group or individual sessions", "Demonstrate safe technique", "Create training plans"],
    ),
    "Library Assistant": (
        "Help visitors find and borrow materials and use library services.",
        ["Check items in and out", "Shelve and organise materials", "Assist with enquiries and events"],
    ),
    "Marine Biologist": (
        "Study ocean life and ecosystems and share the findings.",
        ["Collect samples and field data", "Analyse and interpret results", "Write research reports"],
    ),
    "Renewable Energy Technician": (
        "Install and maintain renewable energy systems such as solar and wind.",
        ["Install and commission equipment", "Perform inspections and maintenance", "Diagnose and repair faults"],
    ),
    "Junior Software Developer": (
        "Join a development team and grow your skills building real software.",
        ["Write and test code", "Fix bugs under guidance", "Take part in code reviews"],
    ),
    "Backend Developer": (
        "Build the server-side logic, APIs and databases behind applications.",
        ["Design and implement APIs", "Manage databases", "Ensure performance and security"],
    ),
    "Full Stack Developer": (
        "Work on both the user interface and the server side of web applications.",
        ["Build frontend and backend features", "Integrate APIs and databases", "Test and deploy releases"],
    ),
    "Mobile App Developer": (
        "Build and maintain mobile apps for phones and tablets.",
        ["Develop app features", "Connect apps to backend services", "Test and publish app updates"],
    ),
    "Software Tester": (
        "Make sure software works well before it reaches users.",
        ["Write and run test cases", "Report and track defects", "Help automate tests"],
    ),
    "Machine Learning Engineer": (
        "Build and deploy machine learning models that solve real problems.",
        ["Prepare data and train models", "Evaluate model performance", "Deploy and monitor models"],
    ),
    "Game Developer": (
        "Create fun, polished gameplay and game systems.",
        ["Implement gameplay features", "Optimise performance", "Collaborate with designers and artists"],
    ),
    "Embedded Systems Developer": (
        "Write software that runs on devices and hardware.",
        ["Develop firmware", "Debug on hardware", "Work with electronics engineers"],
    ),
    "Registered Nurse": (
        "Deliver professional nursing care and coordinate patient treatment.",
        ["Assess and plan patient care", "Administer medication", "Collaborate with doctors and other staff"],
    ),
    "Emergency Nurse": (
        "Provide fast, skilled care for patients in urgent situations.",
        ["Triage and stabilise patients", "Assist in emergency procedures", "Communicate calmly with patients and families"],
    ),
    "Pediatric Nurse": (
        "Care for infants, children and teenagers and support their families.",
        ["Assess and monitor young patients", "Give treatments and vaccinations", "Support and inform parents"],
    ),
    "Home Care Nurse": (
        "Deliver nursing care to patients in their own homes.",
        ["Visit patients and assess needs", "Provide treatments and wound care", "Coordinate with the care team"],
    ),
    "Mental Health Nurse": (
        "Support people with mental health needs through care and recovery.",
        ["Assess mental health needs", "Support treatment plans", "Provide a safe, supportive environment"],
    ),
    "Nursing Assistant": (
        "Help nurses care for patients on the ward.",
        ["Assist with hygiene, meals and mobility", "Monitor and record vital signs", "Support the nursing team"],
    ),
    "Construction Site Manager": (
        "Lead the day-to-day running of a construction site.",
        ["Coordinate crews and subcontractors", "Monitor schedule, budget and quality", "Enforce site safety"],
    ),
    "Bricklayer": (
        "Build and repair walls and structures from brick and block.",
        ["Read plans and set out work", "Lay bricks and mortar accurately", "Maintain safe working practices"],
    ),
    "Construction Worker": (
        "Support building projects with a range of site tasks.",
        ["Prepare and clear work areas", "Handle materials and tools", "Assist skilled tradespeople"],
    ),
    "Structural Engineer": (
        "Ensure buildings and structures are safe and stable.",
        ["Analyse structural loads", "Prepare designs and drawings", "Inspect structures on site"],
    ),
    "Quantity Surveyor": (
        "Manage construction costs from estimate to completion.",
        ["Prepare cost estimates and budgets", "Measure work and materials", "Monitor payments and contracts"],
    ),
    "Crane Operator": (
        "Operate cranes to move materials safely on site.",
        ["Inspect and operate the crane", "Follow signals and lift plans", "Keep safety and maintenance records"],
    ),
    "Roofer": (
        "Install and repair roofs to keep buildings weatherproof.",
        ["Install roofing materials", "Repair leaks and damage", "Work safely at height"],
    ),
    "Building Inspector": (
        "Check that buildings meet safety and building regulations.",
        ["Inspect construction work", "Identify violations and risks", "Write inspection reports"],
    ),
    "Architectural Technologist": (
        "Turn architectural concepts into detailed technical drawings.",
        ["Produce technical drawings", "Check designs against regulations", "Coordinate with architects and engineers"],
    ),
    "Heavy Equipment Operator": (
        "Operate machinery such as excavators and loaders for earthworks.",
        ["Operate and inspect heavy equipment", "Move and grade earth and materials", "Follow site safety rules"],
    ),
    "Welder": (
        "Join metal parts using welding techniques to precise standards.",
        ["Read blueprints and prepare materials", "Perform welds and inspect quality", "Follow safety procedures"],
    ),
    "Scaffolder": (
        "Erect and dismantle scaffolding that gives workers safe access.",
        ["Assemble and dismantle scaffolding", "Inspect structures for safety", "Work as part of a team at height"],
    ),
}


def job_details(job):
    """Return a description and responsibilities for a job, with a generic fallback."""
    description, responsibilities = _DETAILS.get(
        job.get("title"),
        (
            "Join the team and contribute to the day-to-day work of this role.",
            ["Carry out the core duties of the role", "Work well with colleagues", "Follow company procedures"],
        ),
    )
    company = job.get("company")
    if company:
        description = f"{description} Join {company} and make a difference."

    # Placeholder address on the reserved ".example" domain, since the data is illustrative.
    slug = re.sub(r"[^a-z0-9]+", "", (company or "company").casefold()) or "company"

    return {
        "description": description,
        "responsibilities": list(responsibilities),
        "contact_email": f"careers@{slug}.example",
    }
