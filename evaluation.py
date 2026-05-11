from typing import List, Dict
from schema import SpecSenseResult


def evaluate_recommendation(result: SpecSenseResult, expected_product_ids: List[str] = None) -> Dict:
    """
    Evaluate the quality of a SpecSense recommendation result.

    Metrics:
    - has_recommendations: bool
    - top_match_score: int (0-100)
    - avg_match_score: float
    - gap_detected: bool
    - constraints_extracted: bool
    - preferences_extracted: bool
    - correct_products: int (if expected_product_ids provided)
    """
    recs = result.recommendations
    scores = [r.match_score for r in recs]

    evaluation = {
        "has_recommendations": len(recs) > 0,
        "num_recommendations": len(recs),
        "top_match_score": max(scores) if scores else 0,
        "avg_match_score": round(sum(scores) / len(scores), 2) if scores else 0.0,
        "gap_detected": not result.gap_detection.perfect_match_found,
        "gap_message": result.gap_detection.message,
        "constraints_extracted": bool(
            result.query_understanding.hard_constraints.budget
            or result.query_understanding.hard_constraints.ram_gb
            or result.query_understanding.hard_constraints.weight_kg
        ),
        "preferences_extracted": len(result.query_understanding.soft_preferences) > 0,
        "soft_preferences": result.query_understanding.soft_preferences,
        "insights": result.insights,
    }

    if expected_product_ids:
        recommended_ids = [r.product_id for r in recs]
        matched = [pid for pid in expected_product_ids if pid in recommended_ids]
        evaluation["correct_products"] = len(matched)
        evaluation["precision"] = len(matched) / len(recommended_ids) if recommended_ids else 0.0

    return evaluation


def format_evaluation_report(evaluation: Dict) -> str:
    """Format evaluation dict as a readable report string."""
    lines = [
        "=== SpecSense Evaluation Report ===",
        f"Recommendations found: {evaluation['num_recommendations']}",
        f"Top match score: {evaluation['top_match_score']}/100",
        f"Avg match score: {evaluation['avg_match_score']}/100",
        f"Hard constraints extracted: {evaluation['constraints_extracted']}",
        f"Soft preferences: {', '.join(evaluation['soft_preferences']) or 'None'}",
        f"Gap detected: {evaluation['gap_detected']}",
    ]
    if evaluation.get("gap_message"):
        lines.append(f"Gap message: {evaluation['gap_message']}")
    lines.append(f"Insights: {evaluation['insights']}")
    if "correct_products" in evaluation:
        lines.append(f"Correct products matched: {evaluation['correct_products']}")
        lines.append(f"Precision: {evaluation['precision']:.2f}")
    return "\n".join(lines)
