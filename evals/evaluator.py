
import re
from typing import TypedDict

from app.generation.generator import generate_answer
from app.guardrails.retrieval_validation import filter_relevant_context
from app.retrieval.retriever import retrieve_context
from evals.dataset import EVALUATION_DATASET
from evals.metrics import (
    answer_relevance,
    faithfulness_score,
    hit_rate_at_k,
    precision_at_k,
    recall_at_k,
    reciprocal_rank_at_k,
    unsupported_question_handling,
    unsupported_retrieval_handling,
)

TOP_K = 5


class EvaluationResult(TypedDict):
    question: str
    category: str
    retrieval_score: float
    precision_score: float
    recall_score: float
    reciprocal_rank_score: float
    answer_score: float
    faithfulness_score: float
    answer: str
    raw_hit_rate_score: float
    raw_precision_score: float
    raw_recall_score: float
    raw_reciprocal_rank_score: float


class EvaluationReport(TypedDict):
    results: list[EvaluationResult]
    average_supported_retrieval_recall: float
    average_hit_rate_at_k: float
    average_precision_at_k: float
    average_recall_at_k: float
    average_mrr_at_k: float
    average_unsupported_retrieval_handling: float
    average_answer_score: float
    average_supported_faithfulness: float
    average_raw_hit_rate_at_k: float
    average_raw_precision_at_k: float
    average_raw_recall_at_k: float
    average_raw_mrr_at_k: float


def _average(values: list[float]) -> float:
    return sum(values) / len(values) if values else 0.0


def evaluate() -> EvaluationReport:
    results: list[EvaluationResult] = []

    total = len(EVALUATION_DATASET)

    for index, item in enumerate(EVALUATION_DATASET, start=1):
        question = item["question"]
        category = item["category"]

        print(
            f"\n[{index}/{total}] Evaluating: {question}",
            flush=True,
        )

        # Step 1: Retrieve context.
        raw_context = retrieve_context(question, top_k=10)

        retrieved_context = filter_relevant_context(
    raw_context,
    question,
)

        # Documents returned by the vector search, before filtering.
        raw_retrieved_document_ids = list(
            dict.fromkeys(
                str(chunk["document_id"])
                for chunk in raw_context
            )
        )

        # Documents remaining after relevance filtering.
        retrieved_document_ids = list(
            dict.fromkeys(
                str(chunk["document_id"])
                for chunk in retrieved_context
            )
        )

        print(
            f"Expected document: {item['expected_document_ids']}",
            flush=True,
        )

        print(
            "Retrieved documents:",
            [
                {
                    "document_id": chunk["document_id"],
                    "distance": round(float(chunk["distance"]), 4),
                }
                for chunk in retrieved_context
            ],
            flush=True,
        )

        # Step 2: Calculate retrieval metrics.
        if category == "supported":
            relevant_document_ids = item["expected_document_ids"]

            if not relevant_document_ids:
                raise ValueError(
                    f"Supported question has no expected documents: {question}"
                )

            retrieval_score = hit_rate_at_k(
                retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )

            precision_score = precision_at_k(
                retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )

            recall_score = recall_at_k(
                retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )

            reciprocal_rank_score = reciprocal_rank_at_k(
                retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )
            raw_hit_rate_score = hit_rate_at_k(
                raw_retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )

            raw_precision_score = precision_at_k(
                raw_retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )

            raw_recall_score = recall_at_k(
                raw_retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )

            raw_reciprocal_rank_score = reciprocal_rank_at_k(
                raw_retrieved_document_ids,
                relevant_document_ids,
                TOP_K,
            )

        else:
            retrieval_score = unsupported_retrieval_handling(
                retrieved_context
            )
            precision_score = 0.0
            recall_score = 0.0
            reciprocal_rank_score = 0.0

        # Step 3: Generate answer.
        print(
            f"[{index}/{total}] Generating answer...",
            flush=True,
        )

        answer = generate_answer(question)

        print(
            f"[{index}/{total}] Answer generated.",
            flush=True,
        )

        # Step 4: Evaluate answer quality.
        if category == "supported":
            answer_score = answer_relevance(
                answer,
                item["expected_answer"],
            )

            claims = [
                sentence.strip()
                for sentence in re.split(
                    r"(?<=[.!?])\s+",
                    answer,
                )
                if sentence.strip()
            ]

            context_text = "\n".join(
                str(chunk["content"])
                for chunk in retrieved_context
            )

            faithfulness = faithfulness_score(
                claims,
                context_text,
            )

        else:
            answer_score = unsupported_question_handling(answer)
            faithfulness = 0.0

        # Step 5: Store result.
        results.append(
        {
        "question": question,
        "category": category,
        "retrieval_score": retrieval_score,
        "precision_score": precision_score,
        "recall_score": recall_score,
        "reciprocal_rank_score": reciprocal_rank_score,
        "raw_hit_rate_score": raw_hit_rate_score,
        "raw_precision_score": raw_precision_score,
        "raw_recall_score": raw_recall_score,
        "raw_reciprocal_rank_score": raw_reciprocal_rank_score,
        "answer_score": answer_score,
        "faithfulness_score": faithfulness,
        "answer": answer,
        }
    )
    # Step 6: Separate supported and unsupported results.
    supported_results = [
        result for result in results
        if result["category"] == "supported"
    ]

    unsupported_results = [
        result for result in results
        if result["category"] == "unsupported"
    ]

    return {
        "results": results,
        "average_hit_rate_at_k": _average(
            [result["retrieval_score"] for result in supported_results]
        ),
        "average_precision_at_k": _average(
            [result["precision_score"] for result in supported_results]
        ),
        "average_recall_at_k": _average(
            [result["recall_score"] for result in supported_results]
        ),
        "average_mrr_at_k": _average(
            [result["reciprocal_rank_score"] for result in supported_results]
        ),
        "average_unsupported_retrieval_handling": _average(
            [result["retrieval_score"] for result in unsupported_results]
        ),
        "average_answer_score": _average(
            [result["answer_score"] for result in results]
        ),
        "average_supported_retrieval_recall": _average(
            [result["recall_score"] for result in supported_results]
        ),
        "average_supported_faithfulness": _average(
            [result["faithfulness_score"] for result in supported_results]
        ),
        "average_raw_hit_rate_at_k": _average(
            [result["raw_hit_rate_score"] for result in supported_results]
        ),
        "average_raw_precision_at_k": _average(
            [result["raw_precision_score"] for result in supported_results]
        ),
        "average_raw_recall_at_k": _average(
            [result["raw_recall_score"] for result in supported_results]
        ),
        "average_raw_mrr_at_k": _average(
            [result["raw_reciprocal_rank_score"] for result in supported_results]
        ),
    }
