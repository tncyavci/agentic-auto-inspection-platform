from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, field_validator

class PaintDamageCondition(str, Enum):
    ORIGINAL = "Orjinal"
    PAINTED = "Boyalı"
    LOCAL_PAINTED = "Lokal Boyalı"
    REPLACED = "Değişen"
    SCRATCHED = "Çizik/Göçük"

class VehicleCategory(str, Enum):
    SEDAN = "Sedan"
    HATCHBACK = "Hatchback"
    SUV = "SUV"
    COUPE = "Coupe"
    STATION_WAGON = "Station Wagon"

class FuelType(str, Enum):
    GASOLINE = "Benzin"
    DIESEL = "Dizel"
    HYBRID = "Hibrit"
    ELECTRIC = "Elektrik"

class TransmissionType(str, Enum):
    MANUAL = "Manuel"
    AUTOMATIC = "Otomatik"
    SEMI_AUTOMATIC = "Yarı Otomatik"

class BodyDamageReport(BaseModel):
    front_bumper: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    rear_bumper: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    bonnet: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    roof: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    left_front_fender: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    right_front_fender: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    left_front_door: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    right_front_door: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    left_rear_door: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    right_rear_door: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    left_rear_fender: PaintDamageCondition = PaintDamageCondition.ORIGINAL
    right_rear_fender: PaintDamageCondition = PaintDamageCondition.ORIGINAL

class EngineHealthReport(BaseModel):
    engine_score: float = Field(..., ge=0.0, le=100.0, description="Engine health score percentage (0-100)")
    oil_leak: bool = False
    coolant_leak: bool = False
    transmission_health_score: float = Field(default=95.0, ge=0.0, le=100.0)
    brake_pad_wear_pct: float = Field(default=20.0, ge=0.0, le=100.0)

class VehicleInspectionReport(BaseModel):
    report_id: str
    vin: str = Field(..., min_length=17, max_length=17, description="Vehicle Identification Number")
    brand: str
    model: str
    year: int = Field(..., ge=1990, le=2027)
    kilometers: int = Field(..., ge=0)
    fuel_type: FuelType
    transmission: TransmissionType
    body_category: VehicleCategory
    engine_displacement_cc: int = Field(default=1598)
    horsepower_hp: int = Field(default=120)
    color: str
    body_damage: BodyDamageReport
    engine_health: EngineHealthReport
    inspector_notes: Optional[str] = None
    parsed_confidence_score: float = Field(default=0.95, ge=0.0, le=1.0)

class ValuationResult(BaseModel):
    report_id: str
    estimated_market_value_tl: float
    min_suggested_price_tl: float
    max_suggested_price_tl: float
    deduction_details: Dict[str, float] = Field(default_factory=dict)
    reliability_index: float = Field(default=0.90, ge=0.0, le=1.0)
    valuation_source_mcp: str = "Automotive-MCP-Valuation-Service"

class ListingDraft(BaseModel):
    report_id: str
    title: str = Field(..., max_length=100)
    description: str
    suggested_price_tl: float
    key_features: List[str] = Field(default_factory=list)
    seo_tags: List[str] = Field(default_factory=list)

class GuardrailAction(str, Enum):
    AUTO_APPROVE = "AUTO_APPROVE"
    ROUTED_TO_HITL = "ROUTED_TO_HITL"
    REJECTED = "REJECTED"

class EvaluationResult(BaseModel):
    report_id: str
    overall_confidence_score: float = Field(..., ge=0.0, le=1.0)
    action: GuardrailAction
    safety_checks_passed: bool = True
    flagged_reasons: List[str] = Field(default_factory=list)
    inspection_report: VehicleInspectionReport
    valuation: ValuationResult
    listing_draft: ListingDraft

class ModerationDecision(BaseModel):
    report_id: str
    moderator_id: str
    approved: bool
    final_price_tl: Optional[float] = None
    moderator_comments: Optional[str] = None
