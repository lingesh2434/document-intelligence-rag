from qdrant_client.models import FieldCondition, Filter, MatchValue

from backend.services.embeddings import generate_query_embedding
from backend.services.vector_store import COLLECTION_NAME, client


def retrieve_relevant_chunks(question, document_id, top_k=3):
    """
    Retrieve the most relevant document chunks from Qdrant.
    """

    # Step 1: Convert the question into a Gemini embedding
    query_vector = generate_query_embedding(question)

    # Step 2: Search only inside the selected document
    search_filter = Filter(
        must=[
            FieldCondition(
                key="document_id",
                match=MatchValue(value=document_id)
            )
        ]
    )

    # Step 3: Retrieve the Top 3 relevant chunks
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        query_filter=search_filter,
        limit=top_k,
        with_payload=True
    )

    # Step 4: Prepare the retrieved information
    retrieved_chunks = []

    for point in results.points:
        retrieved_chunks.append({
            "text": point.payload["text"],
            "filename": point.payload["filename"],
            "page_number": point.payload["page_number"],
            "chunk_id": point.payload["chunk_id"],
            "document_id": point.payload["document_id"],
            "score": point.score
        })

    return retrieved_chunks