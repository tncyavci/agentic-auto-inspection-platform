from typing import Dict, Any
from schemas.models import EvaluationResult
from agents.ocr_agent import ocr_agent
from agents.valuation_agent import valuation_agent
from agents.marketing_agent import marketing_agent
from agents.guardrail_agent import guardrail_agent

class AgenticInspectionOrchestrator:
    """
    Unified Orchestrator linking the 4 sub-agents:
    1. Vision/Document Extraction (OCR Agent)
    2. MCP Valuation & Pricing (Valuation Agent)
    3. Listing Copy Generation (Marketing Agent)
    4. Guardrails & HITL Moderation (Guardrail Agent)
    """
    def run_pipeline(self, raw_inspection_data: Dict[str, Any]) -> EvaluationResult:
        # Step 1: Parse and validate inspection document
        inspection_report = ocr_agent.parse_inspection_document(raw_inspection_data)

        # Step 2: Valuation via MCP tools
        valuation_result = valuation_agent.calculate_valuation(inspection_report)

        # Step 3: Marketing & Copy Generation
        listing_draft = marketing_agent.generate_listing_draft(inspection_report, valuation_result)

        # Step 4: Guardrail evaluation & action routing
        evaluation_result = guardrail_agent.evaluate_pipeline(
            inspection_report,
            valuation_result,
            listing_draft
        )

        return evaluation_result

orchestrator = AgenticInspectionOrchestrator()
