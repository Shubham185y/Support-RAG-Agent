from app.core.database import get_connection
from app.ingestion.chunker import chunk_text
from app.ingestion.embedder import generate_embeddings
from app.ingestion.loader import load_documents
from app.retrieval.vector_store import store_chunks


def ingest_documents() -> None:
    documents = load_documents()

    print(f"\nLoaded {len(documents)} documents.\n")

    total_chunks = 0
    processed_documents = 0

    for document in documents:
        document_id = document["document_id"]
        file_name = document["file_name"]
        content = document["content"]

        # Skip documents with missing required information
        if document_id is None or file_name is None or content is None:
            print(f"Skipping invalid document: {file_name}")
            continue

        # Step 1: Split document into chunks
        chunks = chunk_text(content)

        # Step 2: Generate embeddings
        embeddings = generate_embeddings(chunks)

        # Step 3: Store chunks and embeddings in PostgreSQL
        store_chunks(
            document_id=document_id,
            file_name=file_name,
            chunks=chunks,
            embeddings=embeddings,
        )

        # Step 4: Remove outdated chunks if the document was reprocessed
        with get_connection() as connection:
            connection.execute(
                """
                DELETE FROM document_chunks
                WHERE document_id = %s AND chunk_index >= %s
                """,
                (document_id, len(chunks)),
            )

        total_chunks += len(chunks)
        processed_documents += 1

        print(f"Processed: {file_name} | Chunks: {len(chunks)}")

    print("\n========== INGESTION SUMMARY ==========")
    print(f"Documents processed: {processed_documents}")
    print(f"Total chunks created: {total_chunks}")
    print("=======================================")


if __name__ == "__main__":
    ingest_documents()
