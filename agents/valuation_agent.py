from schemas.models import VehicleInspectionReport, ValuationResult, PaintDamageCondition
from mcp_server.valuation_mcp import mcp_valuation_server

class ValuationAgent:
    """
    Sub-Agent 2: Leverages Model Context Protocol (MCP) valuation tools to determine
    fair market value, mileage deductions, and paint/body impact.
    """
    def calculate_valuation(self, report: VehicleInspectionReport) -> ValuationResult:
        # Count paint and replacement conditions
        damage_dict = report.body_damage.model_dump()
        replaced_count = sum(1 for val in damage_dict.values() if val == PaintDamageCondition.REPLACED.value)
        painted_count = sum(1 for val in damage_dict.values() if val in [PaintDamageCondition.PAINTED.value, PaintDamageCondition.LOCAL_PAINTED.value])

        # Query MCP Valuation Server tool
        mcp_res = mcp_valuation_server.estimate_market_value(
            brand=report.brand,
            model=report.model,
            year=report.year,
            kilometers=report.kilometers,
            replaced_parts_count=replaced_count,
            painted_parts_count=painted_count,
            engine_score=report.engine_health.engine_score
        )

        return ValuationResult(
            report_id=report.report_id,
            estimated_market_value_tl=mcp_res["estimated_market_value_tl"],
            min_suggested_price_tl=mcp_res["min_suggested_price_tl"],
            max_suggested_price_tl=mcp_res["max_suggested_price_tl"],
            deduction_details=mcp_res["deduction_details"],
            reliability_index=mcp_res["reliability_index"]
        )

valuation_agent = ValuationAgent()
