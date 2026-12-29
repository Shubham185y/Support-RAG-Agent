from app.retrieval.retriever import retrieve_context

questions = [
    "How can I protect my online banking account?",
    "Does DemoBank offer cryptocurrency trading?",
]

for question in questions:
    print("\n" + "=" * 80)
    print(f"QUESTION: {question}")
    print("=" * 80)

    results = retrieve_context(question, top_k=10)

    for rank, chunk in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"Document: {chunk['document_id']}")
        print(f"Distance: {float(chunk['distance']):.4f}")
        print(f"Content: {str(chunk['content'])[:350]}")