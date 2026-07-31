import pytest
import json
from schemas.models import VehicleInspectionReport, GuardrailAction, PaintDamageCondition
from agents.ocr_agent import ocr_agent
from agents.valuation_agent import valuation_agent
from agents.marketing_agent import marketing_agent
from agents.guardrail_agent import guardrail_agent
from orchestrator import orchestrator
from mcp_server.valuation_mcp import mcp_valuation_server

@pytest.fixture
def sample_raw_data():
    with open("samples/sample_inspection_report.json", "r", encoding="utf-8") as f:
        return json.load(f)

def test_ocr_agent_parsing(sample_raw_data):
    report = ocr_agent.parse_inspection_document(sample_raw_data)
    assert report.brand == "BMW"
    assert report.model == "320i"
    assert report.year == 2020
    assert report.body_damage.front_bumper == PaintDamageCondition.PAINTED

def test_mcp_valuation_server():
    res = mcp_valuation_server.estimate_market_value(
        brand="BMW",
        model="320i",
        year=2020,
        kilometers=65000,
        replaced_parts_count=0,
        painted_parts_count=2,
        engine_score=94.5
    )
    assert "estimated_market_value_tl" in res
    assert res["estimated_market_value_tl"] > 1000000.0
    assert "deduction_details" in res

def test_orchestrator_pipeline_auto_approve(sample_raw_data):
    result = orchestrator.run_pipeline(sample_raw_data)
    assert result.report_id == "REP-2026-8841"
    assert result.action in [GuardrailAction.AUTO_APPROVE, GuardrailAction.ROUTED_TO_HITL]
    assert result.listing_draft.title != ""
    assert result.valuation.estimated_market_value_tl > 0

def test_guardrail_agent_hitl_routing(sample_raw_data):
    # Mutate data to trigger HITL routing
    sample_raw_data["engine_health"]["oil_leak"] = True
    sample_raw_data["engine_health"]["engine_score"] = 68.0
    
    result = orchestrator.run_pipeline(sample_raw_data)
    assert result.action == GuardrailAction.ROUTED_TO_HITL
    assert len(result.flagged_reasons) >= 1
    assert "Motorda Yağ veya Sıvı Kaçağı Tespit Edildi" in result.flagged_reasons
