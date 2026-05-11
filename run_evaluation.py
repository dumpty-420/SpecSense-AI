from product_matcher import build_specsense_chain
from evaluation import evaluate_recommendation, format_evaluation_report

TEST_QUERIES = [
    {
        "query": "Looking for a lightweight laptop under ₹50000, good for coding and long battery backup",
        "expected_ids": [],
    },
    {
        "query": "Need a gaming laptop with at least 16GB RAM and dedicated GPU under ₹80000",
        "expected_ids": [],
    },
    {
        "query": "Budget smartphone under ₹15000 with good camera and battery life",
        "expected_ids": [],
    },
]


def main():
    print("SpecSense AI — Evaluation Run")
    print("=" * 50)

    chain = build_specsense_chain()

    for i, test in enumerate(TEST_QUERIES, 1):
        print(f"\n--- Test {i} ---")
        print(f"Query: {test['query']}")

        try:
            result = chain.invoke({"user_query": test["query"]})
            evaluation = evaluate_recommendation(result, test["expected_ids"])
            report = format_evaluation_report(evaluation)
            print(report)
        except Exception as e:
            print(f"Error: {e}")

        print("-" * 50)


if __name__ == "__main__":
    main()
