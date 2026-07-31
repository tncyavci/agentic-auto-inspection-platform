from typing import Dict, Any
from schemas.models import VehicleInspectionReport, BodyDamageReport, EngineHealthReport, PaintDamageCondition, VehicleCategory, FuelType, TransmissionType

class InspectionOCRAgent:
    """
    Sub-Agent 1: Ingests unstructured vehicle inspection documents or vision OCR outputs
    and converts them into validated Pydantic v2 schemas.
    """
    def parse_inspection_document(self, raw_document_data: Dict[str, Any]) -> VehicleInspectionReport:
        # Extract body damage map or fallback to default
        raw_body = raw_document_data.get("body_damage", {})
        body_report = BodyDamageReport(
            front_bumper=PaintDamageCondition(raw_body.get("front_bumper", "Orjinal")),
            rear_bumper=PaintDamageCondition(raw_body.get("rear_bumper", "Orjinal")),
            bonnet=PaintDamageCondition(raw_body.get("bonnet", "Orjinal")),
            roof=PaintDamageCondition(raw_body.get("roof", "Orjinal")),
            left_front_fender=PaintDamageCondition(raw_body.get("left_front_fender", "Orjinal")),
            right_front_fender=PaintDamageCondition(raw_body.get("right_front_fender", "Orjinal")),
            left_front_door=PaintDamageCondition(raw_body.get("left_front_door", "Orjinal")),
            right_front_door=PaintDamageCondition(raw_body.get("right_front_door", "Orjinal")),
            left_rear_door=PaintDamageCondition(raw_body.get("left_rear_door", "Orjinal")),
            right_rear_door=PaintDamageCondition(raw_body.get("right_rear_door", "Orjinal")),
            left_rear_fender=PaintDamageCondition(raw_body.get("left_rear_fender", "Orjinal")),
            right_rear_fender=PaintDamageCondition(raw_body.get("right_rear_fender", "Orjinal")),
        )

        raw_engine = raw_document_data.get("engine_health", {})
        engine_report = EngineHealthReport(
            engine_score=float(raw_engine.get("engine_score", 92.0)),
            oil_leak=bool(raw_engine.get("oil_leak", False)),
            coolant_leak=bool(raw_engine.get("coolant_leak", False)),
            transmission_health_score=float(raw_engine.get("transmission_health_score", 95.0))
        )

        report = VehicleInspectionReport(
            report_id=str(raw_document_data.get("report_id", "REP-DEFAULT-001")),
            vin=str(raw_document_data.get("vin", "WBA1234567890ABCD")),
            brand=str(raw_document_data.get("brand", "BMW")),
            model=str(raw_document_data.get("model", "320i")),
            year=int(raw_document_data.get("year", 2020)),
            kilometers=int(raw_document_data.get("kilometers", 65000)),
            fuel_type=FuelType(raw_document_data.get("fuel_type", "Benzin")),
            transmission=TransmissionType(raw_document_data.get("transmission", "Otomatik")),
            body_category=VehicleCategory(raw_document_data.get("body_category", "Sedan")),
            engine_displacement_cc=int(raw_document_data.get("engine_displacement_cc", 1598)),
            horsepower_hp=int(raw_document_data.get("horsepower_hp", 170)),
            color=str(raw_document_data.get("color", "Beyaz")),
            body_damage=body_report,
            engine_health=engine_report,
            inspector_notes=raw_document_data.get("inspector_notes"),
            parsed_confidence_score=float(raw_document_data.get("parsed_confidence_score", 0.94))
        )
        return report

ocr_agent = InspectionOCRAgent()
