import os
import sys

try:
    import docx
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
    from docx.oxml import parse_xml, OxmlElement
    from docx.oxml.ns import nsdecls, qn
except ImportError:
    os.system(f"{sys.executable} -m pip install python-docx")
    import docx
    from docx.shared import Inches, Pt, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
    from docx.oxml import parse_xml, OxmlElement
    from docx.oxml.ns import nsdecls, qn


def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def create_document():
    doc = docx.Document()

    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    title_p = doc.add_paragraph()
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title_p.paragraph_format.space_before = Pt(120)
    title_p.paragraph_format.space_after = Pt(12)
    run_title = title_p.add_run("Technical Documentation")
    run_title.font.name = "Arial"
    run_title.font.size = Pt(28)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(31, 78, 121)

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.paragraph_format.space_after = Pt(24)
    run_sub = sub_p.add_run("AI Service Desk Platform\nDate: August 06, 2025 | Version: 1.0")
    run_sub.font.name = "Arial"
    run_sub.font.size = Pt(14)
    run_sub.font.color.rgb = RGBColor(89, 89, 89)

    doc.add_page_break()

    h1 = doc.add_heading("Revision History", level=1)
    h1.runs[0].font.color.rgb = RGBColor(31, 78, 121)

    table = doc.add_table(rows=2, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Version", "Date", "Author", "Description"]
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        hdr_cells[i].paragraphs[0].runs[0].font.bold = True
        hdr_cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(hdr_cells[i], "1F4E79")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)

    row1_cells = table.rows[1].cells
    data = ["1.0", "06-Aug-2025", "AI Service Desk Engineering Team", "Initial technical documentation draft"]
    for i, val in enumerate(data):
        row1_cells[i].text = val
        set_cell_background(row1_cells[i], "F2F2F2")
        set_cell_margins(row1_cells[i], top=100, bottom=100, left=150, right=150)

    doc.add_paragraph().paragraph_format.space_after = Pt(18)

    h_toc = doc.add_heading("Table of Contents", level=1)
    h_toc.runs[0].font.color.rgb = RGBColor(31, 78, 121)

    toc_items = [
        "1. Introduction",
        "    1.1 Purpose",
        "    1.2 Scope",
        "    1.3 Intended Audience",
        "    1.4 References",
        "    1.5 Acronyms and Definitions",
        "2. System Overview",
        "    2.1 High-Level Architecture",
        "    2.2 System flow - Key Components",
        "    2.3 User Roles and Access Levels",
        "3. Functional Requirements",
        "    3.1 Module/Feature Name",
        "    3.2 Inputs/Outputs",
        "    3.3 Business Rules",
        "    3.4 Error Handling",
        "4. Non-Functional Requirements",
        "    4.1 Performance",
        "    4.2 Security",
        "    4.3 Availability",
        "    4.4 Maintainability",
        "5. Data Model / Database Design",
        "    5.1 Entity-Relationship Diagram",
        "    5.2 Tables and Fields",
        "    5.3 Indexes and Keys",
        "    5.4 Sample Data",
        "6. Integration Points",
        "    6.1 External Systems",
        "    6.2 APIs Used",
        "    6.3 Data Flow Diagram",
        "    6.4 Authentication/Authorization",
        "7. Test Strategy",
        "    7.1 Test Scenarios",
        "    7.2 Expected Results",
        "    7.3 Traceability to Requirements",
        "8. Deployment & Configuration",
        "    8.1 Environments",
        "    8.2 Setup Steps",
        "    8.3 Configuration Files and Parameters",
        "9. Appendix",
        "    Glossary",
        "    Screenshots",
        "    Code Snippets",
        "    References",
    ]

    for item in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(item)
        run.font.name = "Arial"
        run.font.size = Pt(11)
        if not item.startswith("    "):
            run.font.bold = True
            run.font.color.rgb = RGBColor(31, 78, 121)

    doc.add_page_break()

    def add_section_header(text):
        h = doc.add_heading(text, level=1)
        h.runs[0].font.color.rgb = RGBColor(31, 78, 121)
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(8)
        return h

    def add_subsection_header(text):
        h = doc.add_heading(text, level=2)
        h.runs[0].font.color.rgb = RGBColor(46, 117, 182)
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(6)
        return h

    def add_body_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = "Arial"
        run.font.size = Pt(10.5)
        return p

    def add_code_block(code):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        set_cell_background(cell, "F2F4F7")
        set_cell_margins(cell, top=100, bottom=100, left=150, right=150)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(code)
        run.font.name = "Consolas"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(30, 30, 30)
        doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # 1. Introduction
    add_section_header("1. Introduction")
    add_subsection_header("1.1 Purpose")
    add_body_p("This document provides complete technical specifications for the AI Service Desk system—an enterprise-grade IT support ticket management platform integrated with Amazon Bedrock AI for automated ticket summarization and intelligent resolution recommendations. It details system architecture, database schema, REST API design, test strategies, performance benchmarks, and Docker container deployment.")

    add_subsection_header("1.2 Scope")
    add_body_p("The scope of this technical documentation includes:")
    add_body_p("• Web API Layer: FastAPI asynchronous web framework running on Uvicorn.")
    add_body_p("• Database & Storage: PostgreSQL 17 database, SQLAlchemy 2.0 Async ORM, and automated Alembic database migrations.")
    add_body_p("• AI Processing Engine: Amazon Bedrock Converse API integration (boto3) using LLM models.")
    add_body_p("• Testing Infrastructure: 46 parameterized unit, integration (5 distinct API modules), and E2E workflow tests, alongside Locust and cProfile performance profiling scripts.")
    add_body_p("• Containerization: Production Docker setup with healthchecks, non-root user security execution (appuser:10001), and named volume data persistence.")

    add_subsection_header("1.3 Intended Audience")
    add_body_p("• Software Engineers & Developers: For feature implementation, code maintenance, and API updates.")
    add_body_p("• DevOps & SRE Engineers: For container orchestration, CI/CD pipeline automation, and production deployments.")
    add_body_p("• QA Engineers: For test suite execution and API validation.")
    add_body_p("• Technical Architects & Product Owners: For architectural review and system capability assessment.")

    add_subsection_header("1.4 References")
    add_body_p("• FastAPI Framework Documentation: https://fastapi.tiangolo.com/")
    add_body_p("• SQLAlchemy 2.0 Async Documentation: https://docs.sqlalchemy.org/")
    add_body_p("• Amazon Bedrock Converse API Reference: https://docs.aws.amazon.com/bedrock/")
    add_body_p("• PostgreSQL 17 Official Documentation: https://www.postgresql.org/docs/17/")
    add_body_p("• Alembic Schema Migration Guide: https://alembic.sqlalchemy.org/")

    add_subsection_header("1.5 Acronyms and Definitions")
    acronym_table = doc.add_table(rows=11, cols=2)
    acronym_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Acronym", "Definition"]
    for i, title in enumerate(headers):
        acronym_table.rows[0].cells[i].text = title
        acronym_table.rows[0].cells[i].paragraphs[0].runs[0].font.bold = True
        acronym_table.rows[0].cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(acronym_table.rows[0].cells[i], "1F4E79")

    pairs = [
        ("API", "Application Programming Interface"),
        ("AWS", "Amazon Web Services"),
        ("CRUD", "Create, Read, Update, Delete"),
        ("DFD", "Data Flow Diagram"),
        ("E2E", "End-to-End"),
        ("ERD", "Entity-Relationship Diagram"),
        ("LLM", "Large Language Model"),
        ("ORM", "Object-Relational Mapping"),
        ("RPS", "Requests Per Second"),
        ("SRE", "Site Reliability Engineering"),
    ]
    for row_idx, (acr, dfn) in enumerate(pairs, start=1):
        row = acronym_table.rows[row_idx]
        row.cells[0].text = acr
        row.cells[1].text = dfn
        bg = "F9FBFD" if row_idx % 2 == 1 else "FFFFFF"
        set_cell_background(row.cells[0], bg)
        set_cell_background(row.cells[1], bg)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # 2. System Overview
    add_section_header("2. System Overview")
    add_subsection_header("2.1 High-Level Architecture")
    add_body_p("The system follows a 3-tier cloud architecture separating Web API, Relational Database, and External AI Services:")
    add_body_p("1. Client Tier: Web Browsers, Mobile Apps, or external HTTP clients initiating HTTPS REST requests on port 8000.")
    add_body_p("2. Web Tier (FastAPI / service_desk_web): Asynchronous Web API server executing business logic, schema validation, and routing.")
    add_body_p("3. Data & AI Tier: PostgreSQL 17 database (service_desk_db) storing relational ticket data with SSL encryption and persistent volume storage (postgres_data), alongside Amazon Bedrock Converse API for LLM intelligence.")

    add_subsection_header("2.2 System flow - Key Components")
    add_body_p("• API Routing Layer (app.api.v1): tickets.py handles HTTP routes for ticket CRUD operations (/tickets/). ai.py handles AI summarization requests (/ai/summarize).")
    add_body_p("• Service Layer (app.services): ticket_service.py orchestrates business logic, validation rules, and repository operations. bedrock_service.py interfaces with Amazon Bedrock API for AI text generation.")
    add_body_p("• Repository Layer (app.repositories): ticket_repository.py executes async database queries (select, add, flush, delete).")
    add_body_p("• Data Model Layer (app.models): ticket_model.py defines the SQLAlchemy Ticket ORM entity mapped to PostgreSQL.")

    add_subsection_header("2.3 User Roles and Access Levels")
    add_body_p("• End User (Requester): Can submit new support tickets (POST /tickets/) and check status (GET /tickets/{id}).")
    add_body_p("• Support Agent (Resolver): Can view all tickets (GET /tickets/), filter by priority/status, update tickets (PUT /tickets/{id}), delete tickets (DELETE /tickets/{id}), and generate AI summaries (POST /ai/summarize).")
    add_body_p("• System Administrator: Full system oversight including health monitoring (GET /health, GET /ready) and execution of database migrations (alembic upgrade head).")

    # 3. Functional Requirements
    add_section_header("3. Functional Requirements")
    add_subsection_header("3.1 Module/Feature Name")
    add_body_p("1. Ticket Management Module (/tickets/): Enables creation, retrieval, filtering, updating, and deletion of support tickets with status and priority tracking.")
    add_body_p("2. AI Summarization Module (/ai/summarize): Consumes user issue descriptions and calls Amazon Bedrock to extract concise summaries and actionable resolution guidance.")
    add_body_p("3. System Health & Readiness Module (/health, /ready, /): Provides automated probes for container orchestrators, verifying server uptime and database connection (SELECT 1).")

    add_subsection_header("3.2 Inputs/Outputs")
    add_body_p("POST /tickets/ (Create Ticket)")
    add_code_block('// Input Payload (CreateTicketRequest)\n{\n  "title": "Printer jammed on 3rd floor",\n  "priority": "high"\n}\n\n// Output Response (TicketResponse, HTTP 201)\n{\n  "id": "2379cdb3-9af7-44c7-9dbb-70324e4a69fd",\n  "title": "Printer jammed on 3rd floor",\n  "priority": "high",\n  "status": "open",\n  "created_at": "2025-08-06T05:47:38.779Z",\n  "is_open": true\n}')

    add_body_p("POST /ai/summarize (AI Ticket Summary)")
    add_code_block('// Input Payload (SummarizeRequest)\n{\n  "ticket_description": "User cannot connect to company Wi-Fi since morning in building B."\n}\n\n// Output Response (SummarizeResponse, HTTP 200)\n{\n  "summary": "User experiencing Wi-Fi connection failure in Building B",\n  "suggested_response": "Check wireless network adapter settings and verify DHCP lease."\n}')

    add_subsection_header("3.3 Business Rules")
    add_body_p("1. Title Validation: Ticket title must be non-empty after whitespace stripping, 3 to 100 characters in length.")
    add_body_p("2. Priority Constraints: Ticket priority must strictly be one of ['low', 'medium', 'high'].")
    add_body_p("3. Default Status: Every newly created ticket is automatically initialized with status = 'open'.")
    add_body_p("4. Status Transitions: Ticket status values are constrained to ['open', 'closed'].")
    add_body_p("5. Entity Existence: Operations targeting a non-existent UUID raise TicketNotFoundError resulting in HTTP 404.")

    add_subsection_header("3.4 Error Handling")
    add_body_p("• Ticket ID Not Found: TicketNotFoundError -> HTTP 404 Not Found ('detail': 'Ticket not found').")
    add_body_p("• Invalid Payload: Pydantic ValidationError -> HTTP 422 Unprocessable Entity.")
    add_body_p("• AWS Bedrock Error: BedrockServiceError -> HTTP 502 Bad Gateway ('detail': 'The AI service is temporarily unavailable').")
    add_body_p("• DB Connection Loss: Exception on /health -> HTTP 503 Service Unavailable ('detail': 'Database unavailable').")

    # 4. Non-Functional Requirements
    add_section_header("4. Non-Functional Requirements")
    add_subsection_header("4.1 Performance")
    add_body_p("• Response Times: CRUD API response times average sub-150ms (POST /tickets/ ~140ms, GET /tickets/ ~93ms).")
    add_body_p("• Throughput: Verified via Locust profile testing to sustain 10+ concurrent users with 0.00% error rate.")
    add_body_p("• Asynchronous Processing: Asynchronous I/O powered by uvicorn and asyncpg.")

    add_subsection_header("4.2 Security")
    add_body_p("• Strict Validation: All input schemas validated by Pydantic V2.")
    add_body_p("• Unprivileged Container Execution: App container runs under non-root system user appuser (UID 10001).")
    add_body_p("• Data Transport Security: Encrypted database connection with SSL (ssl=on).")
    add_body_p("• Credential Protection: Application secrets isolated strictly in environment variables (.env).")

    add_subsection_header("4.3 Availability")
    add_body_p("• Container Healthchecks: PostgreSQL monitored via pg_isready; FastAPI monitored via /ready.")
    add_body_p("• Service Dependency Ordering: depends_on: condition: service_healthy ensures DB readiness before startup.")
    add_body_p("• Persistent Data Storage: Named volume postgres_data prevents data loss across container restarts.")

    add_subsection_header("4.4 Maintainability")
    add_body_p("• Automated Schema Migrations: Startup script (docker-entrypoint.sh) runs alembic upgrade head automatically.")
    add_body_p("• Parameterized Test Suite: 46 automated unit, integration, and E2E test cases.")
    add_body_p("• Profiling Tools: Integrated profile_locust.py and profile_test.py (cProfile) scripts.")

    # 5. Data Model / Database Design
    add_section_header("5. Data Model / Database Design")
    add_subsection_header("5.1 Entity-Relationship Diagram")
    add_body_p("Table: tickets (id UUID PK, title VARCHAR(100), priority VARCHAR(20), status VARCHAR(20), created_at TIMESTAMPTZ).")

    add_subsection_header("5.2 Tables and Fields")
    db_table = doc.add_table(rows=6, cols=5)
    db_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Column Name", "Data Type", "Constraints", "Default Value", "Description"]
    for i, title in enumerate(headers):
        db_table.rows[0].cells[i].text = title
        db_table.rows[0].cells[i].paragraphs[0].runs[0].font.bold = True
        db_table.rows[0].cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(db_table.rows[0].cells[i], "1F4E79")

    db_rows = [
        ("id", "UUID", "Primary Key, NOT NULL", "uuid.uuid4()", "Unique ticket identifier"),
        ("title", "VARCHAR(100)", "NOT NULL", "None", "Brief ticket title"),
        ("priority", "VARCHAR(20)", "NOT NULL", "None", "Priority (low, medium, high)"),
        ("status", "VARCHAR(20)", "NOT NULL", "'open'", "Status (open, closed)"),
        ("created_at", "TIMESTAMPTZ", "NOT NULL", "now()", "Timestamp of creation"),
    ]
    for row_idx, row_data in enumerate(db_rows, start=1):
        row = db_table.rows[row_idx]
        for col_idx, val in enumerate(row_data):
            row.cells[col_idx].text = val
            bg = "F9FBFD" if row_idx % 2 == 1 else "FFFFFF"
            set_cell_background(row.cells[col_idx], bg)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    add_subsection_header("5.3 Indexes and Keys")
    add_body_p("• Primary Key Index: PRIMARY KEY (id) on table tickets.")
    add_body_p("• Schema Migration Index: Table alembic_version with PRIMARY KEY (version_num) tracking active migration head (2985c1d713ff).")

    add_subsection_header("5.4 Sample Data")
    add_code_block("INSERT INTO tickets (id, title, priority, status, created_at)\nVALUES (\n    '2379cdb3-9af7-44c7-9dbb-70324e4a69fd',\n    'Cannot access corporate VPN',\n    'high',\n    'open',\n    NOW()\n);")

    # 6. Integration Points
    add_section_header("6. Integration Points")
    add_subsection_header("6.1 External Systems")
    add_body_p("1. Amazon Bedrock (AWS Bedrock Runtime): Generates ticket summaries and action recommendations via boto3 client.")
    add_body_p("2. PostgreSQL 17 Database: Relational datastore accessed asynchronously via asyncpg.")

    add_subsection_header("6.2 APIs Used")
    add_body_p("• Amazon Bedrock Converse API: client.converse(modelId=..., messages=..., inferenceConfig=...).")

    add_subsection_header("6.3 Data Flow Diagram")
    add_body_p("Client -> FastAPI App (web) -> Service Layer -> PostgreSQL 17 (db) / Amazon Bedrock API.")

    add_subsection_header("6.4 Authentication/Authorization")
    add_body_p("• AWS API Credentials: Authenticated using AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, and AWS_REGION supplied via .env.")
    add_body_p("• CORS Middleware: CORSMiddleware configured in app/main.py allowing cross-origin requests.")

    # 7. Test Strategy
    add_section_header("7. Test Strategy")
    add_subsection_header("7.1 Test Scenarios")
    add_body_p("1. Unit Tests (tests/unit/test_ticket_service.py): 18 test cases validating business logic, input constraints, repository failures, and priority filters using an in-memory mocked repository.")
    add_body_p("2. Integration Tests (tests/integration/): 26 test cases across 5 dedicated modules testing real FastAPI HTTP endpoint behavior:")
    add_body_p("   - test_ticket_create_api.py: Valid and invalid payload creation (201, 422).")
    add_body_p("   - test_ticket_read_api.py: Retrieval and query filtering by priority/status (200, 404).")
    add_body_p("   - test_ticket_update_api.py: Ticket updating and missing ID handling (200, 404).")
    add_body_p("   - test_ticket_delete_api.py: Ticket deletion validation (200, 404).")
    add_body_p("   - test_system_and_ai_api.py: System endpoints (/, /ready) and mocked AI summarization (200).")
    add_body_p("3. End-to-End Tests (tests/e2e/test_ticket_workflow.py): 2 test cases verifying full ticket lifecycle: creation -> retrieval -> modification -> deletion -> verification of removal.")
    add_body_p("4. Performance Tests (profile_test.py & profile_locust.py): CPU profiling via Python cProfile and HTTP load testing via Locust.")

    add_subsection_header("7.2 Expected Results")
    add_code_block("collected 46 items\n\ntests/e2e/test_ticket_workflow.py PASSED (2 tests)\ntests/integration/test_system_and_ai_api.py PASSED (4 tests)\ntests/integration/test_ticket_create_api.py PASSED (7 tests)\ntests/integration/test_ticket_delete_api.py PASSED (4 tests)\ntests/integration/test_ticket_read_api.py PASSED (7 tests)\ntests/integration/test_ticket_update_api.py PASSED (4 tests)\ntests/unit/test_ticket_service.py PASSED (18 tests)\n\n============================= 46 passed in 1.40s ==============================")

    add_subsection_header("7.3 Traceability to Requirements")
    test_table = doc.add_table(rows=7, cols=4)
    test_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Requirement", "Functional/Non-Functional Requirement", "Test Suite", "Result"]
    for i, title in enumerate(headers):
        test_table.rows[0].cells[i].text = title
        test_table.rows[0].cells[i].paragraphs[0].runs[0].font.bold = True
        test_table.rows[0].cells[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(test_table.rows[0].cells[i], "1F4E79")

    test_rows = [
        ("FR-01", "Ticket Creation & Input Validation", "test_ticket_create_api.py", "PASSED"),
        ("FR-02", "Ticket Listing & Priority/Status Filtering", "test_ticket_read_api.py", "PASSED"),
        ("FR-03", "Ticket Update & State Transitions", "test_ticket_update_api.py", "PASSED"),
        ("FR-04", "Ticket Deletion & 404 Error Verification", "test_ticket_delete_api.py", "PASSED"),
        ("FR-05", "AI Summarization Integration", "test_system_and_ai_api.py", "PASSED"),
        ("NFR-01", "Sub-150ms Response Times & Load Support", "profile_test.py & profile_locust.py", "PASSED"),
    ]
    for row_idx, row_data in enumerate(test_rows, start=1):
        row = test_table.rows[row_idx]
        for col_idx, val in enumerate(row_data):
            row.cells[col_idx].text = val
            bg = "F9FBFD" if row_idx % 2 == 1 else "FFFFFF"
            set_cell_background(row.cells[col_idx], bg)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # 8. Deployment & Configuration
    add_section_header("8. Deployment & Configuration")
    add_subsection_header("8.1 Environments")
    add_body_p("• Development: Local environment running FastAPI via Uvicorn dev server on http://127.0.0.1:8000.")
    add_body_p("• Staging / QA: Multi-container Docker Compose environment with local PostgreSQL 17 and Alembic auto-migrations.")
    add_body_p("• Production: Containerized Docker environment deployed to cloud infrastructure (AWS ECS / EKS) connected to managed PostgreSQL.")

    add_subsection_header("8.2 Setup Steps")
    add_code_block("# 1. Clone repository & setup venv\ngit clone https://github.com/jyotsnamathi-goml/ai-service-desk.git\ncd ai-service-desk\npython -m venv .venv\n.venv\\Scripts\\Activate.ps1\npip install -r requirements.txt\n\n# 2. Configure .env file\nDATABASE_URL=postgresql+asyncpg://user:password@db:5432/service_desk_db\nAWS_REGION=us-east-1\nAWS_ACCESS_KEY_ID=your_key\nAWS_SECRET_ACCESS_KEY=your_secret\n\n# 3. Launch Docker containers\ndocker compose up --build -d")

    add_subsection_header("8.3 Configuration Files and Parameters")
    add_body_p("• Dockerfile: Multi-stage build based on python:3.11-slim, non-root user appuser (UID 10001), Entrypoint /app/docker-entrypoint.sh.")
    add_body_p("• docker-compose.yml: Orchestrates db (PostgreSQL 17, SSL, healthcheck) and web services.")
    add_body_p("• docker-entrypoint.sh: Executes alembic upgrade head prior to uvicorn app startup.")
    add_body_p("• pytest.ini: Configures testpaths = tests and asyncio mode auto.")

    # 9. Appendix
    add_section_header("9. Appendix")
    add_subsection_header("Glossary")
    add_body_p("• Alembic: Database migration tool for SQLAlchemy.")
    add_body_p("• Asyncpg: Fast, asynchronous PostgreSQL database client library for Python.")
    add_body_p("• FastAPI: Modern, fast web framework for building APIs with Python.")
    add_body_p("• Pydantic: Data validation and settings management using Python type annotations.")
    add_body_p("• Uvicorn: Lightning-fast ASGI web server implementation for Python.")

    add_subsection_header("Screenshots")
    add_body_p("Docker Compose Container Status (docker compose ps):")
    add_code_block("NAME               IMAGE                 COMMAND                  SERVICE   STATUS\nservice_desk_db    postgres:17           \"docker-entrypoint.s…\"   db        Up 2 hours (healthy)\nservice_desk_web   ai-service-desk-web   \"/app/docker-entrypo…\"   web       Up (healthy)")

    add_subsection_header("Code Snippets")
    add_body_p("Entrypoint Script (docker-entrypoint.sh):")
    add_code_block("#!/bin/sh\nset -e\n\necho \"Running database migrations...\"\nalembic upgrade head\n\necho \"Starting FastAPI application...\"\nexec \"$@\"")

    add_subsection_header("References")
    add_body_p("• GitHub Repository: https://github.com/jyotsnamathi-goml/ai-service-desk")
    add_body_p("• Docker Official Documentation: https://docs.docker.com/")
    add_body_p("• Pytest Documentation: https://docs.pytest.org/")

    output_path = r"d:\GOML\ai-service-desk\Technical_Documentation.docx"
    doc.save(output_path)
    print(f"Document successfully created at: {output_path}")

if __name__ == "__main__":
    create_document()
