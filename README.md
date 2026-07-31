# 🚗 Agentic Automotive Inspection & Listing Automation Platform
> A production-grade **Forward-Deployed AI System** designed for automotive marketplaces. Automates vehicle inspection document ingestion, market valuation via Model Context Protocol (MCP), listing copy generation, and Human-in-the-Loop (HITL) moderation.

---

## 🌟 Architectural Features

1. **Sub-Agent Multi-Agent Pipeline:**
   - **OCR & Document Extraction Agent:** Ingests raw inspection reports / Vision OCR JSON into validated Pydantic v2 schemas (`VehicleInspectionReport`).
   - **Valuation & Pricing Agent:** Queries Model Context Protocol (`FastMCP`) tools to calculate fair market values and damage deductions (`ValuationResult`).
   - **Marketing Copy Agent:** Generates SEO-optimized listing titles, marketing bullet points, and tags (`ListingDraft`).
   - **Guardrail & Evaluation Agent:** Computes weighted confidence scores, evaluates safety checks, and routes items to `AUTO_APPROVE` or `ROUTED_TO_HITL` (`EvaluationResult`).
2. **Model Context Protocol (MCP) Integration:** Exposes standardized market valuation and accident database query tools via FastMCP.
3. **n8n Workflow Automation:** Seamless webhook integration for event-driven document processing.
4. **Human-in-the-Loop (HITL) Moderation Dashboard:** Built with Streamlit for human moderators to review flagged listings, adjust pricing, and approve/reject drafts.
5. **Production Ready:** Built with `FastAPI`, `Pydantic v2`, `Pytest`, `Uvicorn`, and clean modular Python 3.11 code.

---

## 📐 System Architecture Diagram

```mermaid
graph TD
    A[Sample Inspection Document PDF / Vision OCR] --> B[Inspection OCR Agent]
    B -->|Validated Inspection Report| C[MCP Valuation Server - FastMCP Tools]
    B -->|Damage & Body Details| D[Marketing Copy Agent]
    C & D --> E[Guardrail & Evaluation Engine]
    E -->|Confidence Score >= 0.85| F[Auto-Approved & n8n Webhook Trigger]
    E -->|Confidence Score < 0.85| G[Streamlit HITL Moderation Dashboard]
```

---

## 📁 Repository Structure

```text
agentic-auto-inspection-platform/
├── app/
│   └── api.py                   # FastAPI application with REST & n8n webhook endpoints
├── agents/
│   ├── ocr_agent.py             # Vision OCR & Document Parsing Sub-Agent
│   ├── valuation_agent.py       # MCP-connected Valuation Sub-Agent
│   ├── marketing_agent.py       # Marketing Copy Generation Sub-Agent
│   └── guardrail_agent.py       # Guardrail & Evaluation Sub-Agent
├── mcp_server/
│   └── valuation_mcp.py         # Model Context Protocol (FastMCP) Valuation Tools
├── schemas/
│   └── models.py                # Pydantic v2 Data Models & Enums
├── workflows/
│   └── n8n_automotive_workflow.json # Exportable n8n workflow definition
├── dashboard/
│   └── app.py                   # Streamlit Human-in-the-Loop Moderation UI
├── samples/
│   └── sample_inspection_report.json # Synthetic automotive inspection report
├── tests/
│   └── test_agents.py           # Pytest suite
├── config.py                    # Environment & model settings
├── main.py                      # CLI Pipeline Runner
├── pyproject.toml               # Package configuration
├── requirements.txt             # Project dependencies
└── README.md                    # System documentation
```

---

## 🚀 Quick Start Guide

### 1. Installation

```bash
# Navigate to project directory
cd /Users/tuncayavci/Desktop/projects/agentic-auto-inspection-platform

# Install dependencies
pip install -r requirements.txt
```

### 2. Run CLI Pipeline Demo

Execute the full 4-agent pipeline on sample automotive inspection data:

```bash
python main.py --sample
```

### 3. Run Automated Tests

Execute the Pytest test suite:

```bash
pytest -v
```

### 4. Start FastAPI Backend & Webhook Server

```bash
uvicorn app.api:app --reload --port 8000
```
- Interactive API Docs: [http://localhost:8000/docs](http://localhost:8000/docs)
- n8n Webhook Endpoint: `POST http://localhost:8000/api/v1/webhook/n8n`

### 5. Launch HITL Moderation Dashboard

```bash
streamlit run dashboard/app.py
```
- Dashboard Access: [http://localhost:8501](http://localhost:8501)

---

## 🔌 API Endpoints Summary

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Service health status |
| `POST` | `/api/v1/inspect` | Runs full 4-agent pipeline on inspection report |
| `POST` | `/api/v1/webhook/n8n` | Event-driven webhook handler for n8n workflows |
| `GET` | `/api/v1/moderation/queue` | Lists items pending Human-in-the-Loop review |
| `POST` | `/api/v1/moderation/decide` | Submits human moderator decision (Approve/Reject) |

---

## 🛡️ License & Author

Created by **Tuncay Avcı** for Forward-Deployed AI Engineering applications.
