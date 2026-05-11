from pydantic import BaseModel, Field
from typing import Literal, List, Optional, Dict, Any


class HardConstraints(BaseModel):
    budget: Optional[float] = Field(None, description="Maximum budget in INR")
    weight_kg: Optional[float] = Field(None, description="Maximum weight in kg")
    ram_gb: Optional[int] = Field(None, description="Minimum RAM in GB")
    storage_gb: Optional[int] = Field(None, description="Minimum storage in GB")
    other: Optional[Dict[str, Any]] = Field(default_factory=dict, description="Other hard constraints")


class QueryUnderstanding(BaseModel):
    hard_constraints: HardConstraints
    soft_preferences: List[str] = Field(description="Soft preference keywords extracted from the query")


class ProductRecommendation(BaseModel):
    product_id: str
    product_name: str
    price: float
    match_score: int = Field(ge=0, le=100, description="Match score 0-100")
    hard_matches: List[str] = Field(description="Hard constraints this product satisfies")
    soft_matches: List[str] = Field(description="Soft preferences this product satisfies")
    trade_offs: List[str] = Field(description="Areas where this product falls short on soft preferences")
    unmet_needs: List[str] = Field(description="Hard or soft needs this product cannot meet")
    recommendation_reason: str = Field(description="One-sentence explainable recommendation rationale")


class GapDetection(BaseModel):
    perfect_match_found: bool
    message: str = Field(description="Message shown when no perfect match exists")


class SpecSenseResult(BaseModel):
    query_understanding: QueryUnderstanding
    recommendations: List[ProductRecommendation]
    gap_detection: GapDetection
    insights: str = Field(description="1-2 sentence overall summary of recommendations")
