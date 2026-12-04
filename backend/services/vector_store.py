
import uuid
from pathlib import Path

from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    FieldCondition,
    Filter,
    MatchValue,
    PointStruct,
    VectorParams,
)

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

# Local Qdrant database
QDRANT_PATH = BASE_DIR / "qdrant_db"

# Connect to Qdrant
client = QdrantClient(path=str(QDRANT_PATH))

# Collection name
COLLECTION_NAME = "document_chunks_3072"


# ==========================================
# CREATE COLLECTION
# ==========================================

def create_collection(vector_size):
    """
    Create the Qdrant collection if it does not exist.
    """

    collections = client.get_collections().collections

    collection_exists = any(
        collection.name == COLLECTION_NAME
        for collection in collections
    )

    if not collection_exists:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(
                size=vector_size,
                distance=Distance.COSINE
            )
        )

        print("Qdrant collection created successfully!")


# ==========================================
# STORE DOCUMENT CHUNKS
# ==========================================

def store_chunks(chunks, vectors, document_id, filename):
    """
    Store document chunks and their embeddings in Qdrant.
    """

    if not chunks:
        raise ValueError("No chunks available to store.")

    if len(chunks) != len(vectors):
        raise ValueError("Chunks and vectors count do not match.")

    vector_size = len(vectors[0])

    create_collection(vector_size)

    points = []

    for chunk, vector in zip(chunks, vectors):

        point = PointStruct(
            id=str(uuid.uuid4()),
            vector=vector,
            payload={
                "document_id": document_id,
                "filename": filename,
                "chunk_id": chunk["chunk_id"],
                "page_number": chunk["page_number"],
                "text": chunk["text"]
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(
        f"Successfully stored {len(points)} chunks in Qdrant!"
    )


# ==========================================
# DELETE DOCUMENT VECTORS
# ==========================================

def delete_document_vectors(document_id):
    """
    Delete all Qdrant vectors belonging to one document.
    Other documents remain untouched.
    """

    collections = client.get_collections().collections

    collection_exists = any(
        collection.name == COLLECTION_NAME
        for collection in collections
    )

    if not collection_exists:
        print("Qdrant collection does not exist.")
        return

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=Filter(
            must=[
                FieldCondition(
                    key="document_id",
                    match=MatchValue(value=document_id)
                )
            ]
        )
    )

    print(
        f"Deleted Qdrant vectors for document: {document_id}"
    )
