from schemas.models import VehicleInspectionReport, ValuationResult, ListingDraft, EvaluationResult, GuardrailAction
from config import settings

class GuardrailEvaluationAgent:
    """
    Sub-Agent 4: Evaluates overall pipeline confidence, checks safety/compliance,
    and decides whether to AUTO_APPROVE or ROUTE TO HITL (Human-in-the-Loop) moderation.
    """
    def evaluate_pipeline(
        self,
        report: VehicleInspectionReport,
        valuation: ValuationResult,
        listing_draft: ListingDraft
    ) -> EvaluationResult:
        flagged_reasons = []

        # Check 1: OCR Confidence
        if report.parsed_confidence_score < 0.85:
            flagged_reasons.append(f"Düşük OCR Güven Skoru: {report.parsed_confidence_score:.2f}")

        # Check 2: Engine Health Threshold
        if report.engine_health.engine_score < 75.0:
            flagged_reasons.append(f"Kritik Motor Sağlığı Skoru: %{report.engine_health.engine_score:.1f}")

        # Check 3: Oil or Coolant Leaks
        if report.engine_health.oil_leak or report.engine_health.coolant_leak:
            flagged_reasons.append("Motorda Yağ veya Sıvı Kaçağı Tespit Edildi")

        # Check 4: Excessive Mileage vs Age
        age = max(1, 2026 - report.year)
        annual_km = report.kilometers / age
        if annual_km > 50000:
            flagged_reasons.append(f"Yüksek Yıllık Kilometre Kullanımı: {annual_km:,.0f} KM/yıl")

        # Calculate weighted confidence score
        base_confidence = report.parsed_confidence_score * valuation.reliability_index
        penalty = len(flagged_reasons) * 0.12
        final_confidence = max(0.10, min(1.0, base_confidence - penalty))

        # Action determination
        if final_confidence >= settings.CONFIDENCE_THRESHOLD_AUTO_APPROVE and len(flagged_reasons) == 0:
            action = GuardrailAction.AUTO_APPROVE
        else:
            action = GuardrailAction.ROUTED_TO_HITL

        return EvaluationResult(
            report_id=report.report_id,
            overall_confidence_score=round(final_confidence, 2),
            action=action,
            safety_checks_passed=(len(flagged_reasons) == 0),
            flagged_reasons=flagged_reasons,
            inspection_report=report,
            valuation=valuation,
            listing_draft=listing_draft
        )

guardrail_agent = GuardrailEvaluationAgent()
