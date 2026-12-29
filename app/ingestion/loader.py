import re
from pathlib import Path

POLICY_DIR = Path("data/knowledge_base/policies")


def load_documents() -> list[dict[str, str | None]]:
    policy_files = list(POLICY_DIR.glob("*.md"))
    documents = []
    for file in policy_files:
        print(file.name)
        content = file.read_text(encoding="utf-8")
        match = re.search(r"Document ID:\** (.+)", content)

        if match:
            document_id = match.group(1).strip()
        else:
            document_id = None
            print(f"Document ID not found in {file.name}")

        documents.append(
            {"document_id": document_id, "file_name": file.name, "content": content}
        )

    print("Total documents loaded:", len(documents))

    for document in documents:
        print(document["document_id"], "->", document["file_name"])

    missing_ids = [
        document for document in documents if document["document_id"] is None
    ]

    print("Documents with missing IDs:", len(missing_ids))

    document_ids = [document["document_id"] for document in documents]

    unique_ids = set(document_ids)

    print("Total IDs:", len(document_ids))
    print("Unique IDs:", len(unique_ids))

    if len(document_ids) != len(unique_ids):
        print("Warning: Duplicate document IDs found!")
    else:
        print("All document IDs are unique!")

    return documents


if __name__ == "__main__":
    documents = load_documents()
