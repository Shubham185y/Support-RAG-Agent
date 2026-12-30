
from app.guardrails.retrieval_validation import filter_relevant_context
from app.retrieval.retriever import retrieve_context
from evals.dataset import EVALUATION_DATASET


def main() -> None:
    print("\n========== RETRIEVAL + GUARDRAIL DIAGNOSTIC ==========\n")

    for index, item in enumerate(EVALUATION_DATASET, start=1):
        question = item["question"]
        expected_document_ids = item["expected_document_ids"]

        print(f"\n[{index}/{len(EVALUATION_DATASET)}]")
        print(f"Question: {question}")
        print(f"Expected documents: {expected_document_ids}")

        retrieved_context = retrieve_context(question, top_k=10)

        if not retrieved_context:
            print("No documents retrieved.")
            print("Guardrail decision: REJECT")
            continue

        print("\nRetrieved documents:")

        for rank, chunk in enumerate(retrieved_context, start=1):
            print(f"\n  Rank: {rank}")
            print(f"  Document ID: {chunk['document_id']}")
            print(f"  Distance: {float(chunk['distance']):.4f}")
            print(f"  File: {chunk['file_name']}")
            print(f"  Content: {chunk['content']}")

        filtered_context = filter_relevant_context(
            retrieved_context,
            question,
        )

        print("\n--- GUARDRAIL RESULT ---")
        print(
            f"Guardrail decision: "
            f"{'ACCEPT' if filtered_context else 'REJECT'}"
        )
        print(f"Chunks retrieved: {len(retrieved_context)}")
        print(f"Chunks retained: {len(filtered_context)}")
        print(
            f"Chunks removed: "
            f"{len(retrieved_context) - len(filtered_context)}"
        )

        print("\nRetained documents:")

        for chunk in filtered_context:
            print(
                f"  {chunk['document_id']} "
                f"(distance: {float(chunk['distance']):.4f})"
            )

        accepted_ids = {
            str(chunk["document_id"])
            for chunk in filtered_context
        }

        if not expected_document_ids:
            print("\nExpected: No supporting documents.")
        else:
            found_ids = accepted_ids.intersection(expected_document_ids)
            print(f"\nExpected documents retained: {sorted(found_ids)}")
            print(
                f"At least one expected document retained: "
                f"{bool(found_ids)}"
            )

    print("\n========== DIAGNOSTIC COMPLETED ==========\n")


if __name__ == "__main__":
    main()
