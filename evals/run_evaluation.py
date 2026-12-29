
from evals.evaluator import evaluate


def main() -> None:
    report = evaluate()

    print("\n========== RAG EVALUATION REPORT ==========\n")

    for result in report["results"]:
        print(f"Question: {result['question']}")
        print(f"Category: {result['category']}")
        print(f"Hit Rate@5: {result['retrieval_score']:.2f}")
        print(f"Precision@5: {result['precision_score']:.2f}")
        print(f"Recall@5: {result['recall_score']:.2f}")
        print(
            f"Reciprocal Rank@5: "
            f"{result['reciprocal_rank_score']:.2f}"
        )
        print(f"Answer Score: {result['answer_score']:.2f}")
        print(f"Answer: {result['answer']}")
        print("-" * 60)
        print(
        f"Faithfulness Score: "
        f"{result['faithfulness_score']:.2f}"
    )

    print("\n========== AVERAGE METRICS ==========\n")

    print(
        f"Average Hit Rate@5: "
        f"{report['average_hit_rate_at_k']:.2f}"
    )

    print(
        f"Average Precision@5: "
        f"{report['average_precision_at_k']:.2f}"
    )

    print(
        f"Average Recall@5: "
        f"{report['average_recall_at_k']:.2f}"
    )

    print(
        f"Mean Reciprocal Rank@5: "
        f"{report['average_mrr_at_k']:.2f}"
    )

    print(
        f"Average Unsupported Retrieval Handling: "
        f"{report['average_unsupported_retrieval_handling']:.2f}"
    )

    print(
        f"Average Answer Score: "
        f"{report['average_answer_score']:.2f}"
    )
    print(
        f"Average Supported Faithfulness: "
        f"{report['average_supported_faithfulness']:.2f}"
    )


if __name__ == "__main__":
    main()
