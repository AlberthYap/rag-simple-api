import hashlib
import re
from typing import List

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

from app.config import get_settings

# Get settings
settings = get_settings()

# Initialize client
client = QdrantClient(url=settings.qdrant_url)

def generate_id(text: str) -> str:
    """
    Function to generate deterministic ID from text.

    Args:
        text (str): Text to generate ID from.

    Returns:
        str: Deterministic ID.
    """

    # Lowercase and remove extra spaces
    text = text.lower().strip()
    text = re.sub(r"\s+", " ", text)
    
    # Generate hash
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def create_collection_if_not_exists():
    """
    Function to create Qdrant collection if it does not exist.
    """
    # Get all collections
    collections = client.get_collections().collections
    existing = [c.name for c in collections]

    # Create collection if it does not exist
    if settings.qdrant_collection_name not in existing:
        client.create_collection(
            collection_name=settings.qdrant_collection_name,
            vectors_config=VectorParams(
                size=settings.vector_size,
                distance=Distance.COSINE,
            ),
        )
        print(f"Collection '{settings.qdrant_collection_name}' created.")
    else:
        print(f"Collection '{settings.qdrant_collection_name}' already exists.")


def insert_documents(docs: List[dict]):
    """
    Function to insert documents into Qdrant. 

    Args:
        docs (List[dict]): List of documents to insert.
    """

    points = []

    for doc in docs:
        point = PointStruct(
            id=generate_id(doc["text"]),
            vector=doc["vector"],
            payload={"text": doc["text"]},
        )
        points.append(point)

    client.upsert(
        collection_name=settings.qdrant_collection_name,
        points=points,
    )

    print(f"{len(points)} documents upserted successfully.")


def search(query_vector: list[float], limit: int = 3):
    """
    Function to perform similarity search.

    Args:
        query_vector (list[float]): Query vector.
        limit (int): Number of results to return.

    Returns:
        List[dict]: List of search results.
    """
    results = client.search(
        collection_name=settings.qdrant_collection_name,
        query_vector=query_vector,
        limit=limit,
    )

    return results
