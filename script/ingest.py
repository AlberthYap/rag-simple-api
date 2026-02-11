# ingest.py

from pathlib import Path
from typing import List

from app.embedding import embed_text
from app.vector_store import create_collection_if_not_exists, insert_documents

DATA_PATH = Path("data/python-doc.txt")

def load_documents(path: Path) -> List[str]:
    """
    Function to load raw text documents from file.
    Each non-empty line is treated as one document.

    Args:
        path (Path): Path to the file.

    Returns:
        List[str]: List of documents.
    """
    if not path.exists():
        raise FileNotFoundError(f"{path} not found.")

    with open(path, "r", encoding="utf-8") as f:
        texts = [line.strip() for line in f if line.strip()]

    return texts


def main():
    print("Starting ingestion process...")

    # Load documents
    print("Loading documents...")
    texts = load_documents(DATA_PATH)
    print(f"{len(texts)} documents loaded.")

    # Ensure collection exists
    print("Ensuring collection exists...")
    create_collection_if_not_exists()

    # Generate embeddings
    print("Generating embeddings...")
    docs_with_vectors = []

    for text in texts:
        vector = embed_text(text)
        docs_with_vectors.append({
            "text": text,
            "vector": vector
        })

    # Insert into Qdrant
    print("Inserting documents into Qdrant...")
    insert_documents(docs_with_vectors)

    print("Ingestion completed successfully!")


if __name__ == "__main__":
    main()
