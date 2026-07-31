from fastapi import FastAPI, HTTPException, status
from typing import Dict, Any, List
from schemas.models import EvaluationResult, ModerationDecision
from orchestrator import orchestrator

app = FastAPI(
    title="Agentic Automotive Inspection & Listing Automation API",
    description="Production-grade API for automated vehicle inspection ingestion, MCP valuation, and HITL moderation.",
    version="1.0.0"
)

# In-memory storage for moderation queue
moderation_queue: Dict[str, EvaluationResult] = {}
processed_history: List[Dict[str, Any]] = []

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "agentic-auto-inspection-platform"}

@app.post("/api/v1/inspect", response_model=EvaluationResult, status_code=status.HTTP_200_OK)
def process_inspection(raw_document_data: Dict[str, Any]):
    """
    Ingests raw inspection report JSON (or OCR payload), runs full 4-agent pipeline,
    and returns evaluation results.
    """
    try:
        result = orchestrator.run_pipeline(raw_document_data)
        
        # If routed to HITL, store in queue
        if result.action == "ROUTED_TO_HITL":
            moderation_queue[result.report_id] = result
            
        processed_history.append({
            "report_id": result.report_id,
            "action": result.action,
            "confidence": result.overall_confidence_score
        })
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Pipeline execution error: {str(e)}")

@app.post("/api/v1/webhook/n8n", status_code=status.HTTP_200_OK)
def n8n_webhook_handler(payload: Dict[str, Any]):
    """
    n8n Workflow Integration Endpoint: Triggered when new inspection report PDF/image is ingested.
    """
    result = orchestrator.run_pipeline(payload)
    return {
        "event": "INSPECTION_PROCESSED",
        "n8n_status": "SUCCESS",
        "report_id": result.report_id,
        "action": result.action,
        "confidence_score": result.overall_confidence_score,
        "title": result.listing_draft.title,
        "price_tl": result.listing_draft.suggested_price_tl
    }

@app.get("/api/v1/moderation/queue", response_model=List[EvaluationResult])
def get_moderation_queue():
    """
    Returns list of items awaiting Human-in-the-Loop (HITL) moderation approval.
    """
    return list(moderation_queue.values())

@app.post("/api/v1/moderation/decide")
def decide_moderation(decision: ModerationDecision):
    """
    Submits human moderator approval or rejection.
    """
    if decision.report_id not in moderation_queue:
        raise HTTPException(status_code=404, detail="Report ID not found in moderation queue")
        
    item = moderation_queue.pop(decision.report_id)
    if decision.approved and decision.final_price_tl:
        item.listing_draft.suggested_price_tl = decision.final_price_tl

    return {
        "status": "DECISION_RECORDED",
        "report_id": decision.report_id,
        "approved": decision.approved,
        "moderator_id": decision.moderator_id,
        "final_price_tl": item.listing_draft.suggested_price_tl
    }
