import pytest
from unittest.mock import MagicMock, patch
from schema import (
    SpecSenseResult, QueryUnderstanding, HardConstraints,
    ProductRecommendation, GapDetection
)
from evaluation import evaluate_recommendation, format_evaluation_report


def make_mock_result(
    budget=50000,
    soft_prefs=None,
    recs=None,
    perfect_match=True,
    gap_message=""
):
    """Helper to create a mock SpecSenseResult."""
    if soft_prefs is None:
        soft_prefs = ["good for coding", "battery backup"]

    if recs is None:
        recs = [
            ProductRecommendation(
                product_id="P001",
                product_name="Lenovo IdeaPad Slim 3",
                price=28999,
                match_score=85,
                hard_matches=["Within budget at ₹28999"],
                soft_matches=["Good for coding", "8hr battery life"],
                trade_offs=["Only 8GB RAM"],
                unmet_needs=[],
                recommendation_reason="Best budget coding laptop."
            )
        ]

    return SpecSenseResult(
        query_understanding=QueryUnderstanding(
            hard_constraints=HardConstraints(budget=budget),
            soft_preferences=soft_prefs,
        ),
        recommendations=recs,
        gap_detection=GapDetection(perfect_match_found=perfect_match, message=gap_message),
        insights="Good overall match for coding within budget."
    )


class TestEvaluation:

    def test_basic_evaluation(self):
        result = make_mock_result()
        evaluation = evaluate_recommendation(result)
        assert evaluation["has_recommendations"] is True
        assert evaluation["num_recommendations"] == 1
        assert evaluation["top_match_score"] == 85
        assert evaluation["avg_match_score"] == 85.0
        assert evaluation["constraints_extracted"] is True
        assert evaluation["preferences_extracted"] is True

    def test_gap_detected(self):
        result = make_mock_result(perfect_match=False, gap_message="No product under ₹20000 meets all criteria.")
        evaluation = evaluate_recommendation(result)
        assert evaluation["gap_detected"] is True
        assert "No product" in evaluation["gap_message"]

    def test_no_recommendations(self):
        result = make_mock_result(recs=[], perfect_match=False, gap_message="No matches found.")
        evaluation = evaluate_recommendation(result)
        assert evaluation["has_recommendations"] is False
        assert evaluation["top_match_score"] == 0
        assert evaluation["avg_match_score"] == 0.0

    def test_correct_products_precision(self):
        result = make_mock_result()
        evaluation = evaluate_recommendation(result, expected_product_ids=["P001", "P002"])
        assert evaluation["correct_products"] == 1
        assert evaluation["precision"] == 1.0

    def test_format_report(self):
        result = make_mock_result()
        evaluation = evaluate_recommendation(result)
        report = format_evaluation_report(evaluation)
        assert "SpecSense Evaluation Report" in report
        assert "85" in report
        assert "coding" in report

    def test_multiple_recommendations(self):
        recs = [
            ProductRecommendation(
                product_id="P001", product_name="Product A", price=28999,
                match_score=90, hard_matches=[], soft_matches=[],
                trade_offs=[], unmet_needs=[], recommendation_reason="Best match."
            ),
            ProductRecommendation(
                product_id="P002", product_name="Product B", price=34999,
                match_score=75, hard_matches=[], soft_matches=[],
                trade_offs=[], unmet_needs=[], recommendation_reason="Good alternative."
            ),
        ]
        result = make_mock_result(recs=recs)
        evaluation = evaluate_recommendation(result)
        assert evaluation["num_recommendations"] == 2
        assert evaluation["top_match_score"] == 90
        assert evaluation["avg_match_score"] == 82.5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
