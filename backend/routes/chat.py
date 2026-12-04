from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.database.operations import get_document
from backend.services.answer_generator import generate_answer
from backend.services.relevance import filter_relevant_chunks
from backend.services.retrieval import retrieve_relevant_chunks

router = APIRouter(
    prefix="/api/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    document_id: str
    question: str = Field(min_length=1)


def is_unavailable_answer(answer):
    """
    Check whether Gemini says the information is unavailable.
    """

    unavailable_phrases = [
        "this information is not available in the uploaded documents",
        "i couldn't find relevant information in the selected documents",
        "this question is unrelated to the uploaded document"
    ]

    answer_lower = answer.lower()

    return any(
        phrase in answer_lower
        for phrase in unavailable_phrases
    )


@router.post("/ask")
def ask_question(request: ChatRequest):

    # Step 1: Validate the question
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # Step 2: Verify that the document exists
    document = get_document(request.document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    # Step 3: Check document indexing status
    if document.status != "indexed":
        raise HTTPException(
            status_code=400,
            detail="Document is not indexed yet."
        )

    # Step 4: Retrieve relevant chunks
    retrieved_chunks = retrieve_relevant_chunks(
        question=question,
        document_id=request.document_id,
        top_k=3
    )

    # Step 5: Filter relevant chunks
    relevant_chunks = filter_relevant_chunks(
        retrieved_chunks
    )

    # Step 6: Reject questions with no relevant chunks
    if not relevant_chunks:
        return {
            "document_id": request.document_id,
            "question": question,
            "answer": (
                "This information is not available "
                "in the uploaded documents."
            ),
            "sources": []
        }

    # Step 7: Generate document-based answer
    answer = generate_answer(
        question=question,
        retrieved_chunks=relevant_chunks
    )

    # Step 8: Check Gemini's response
    if is_unavailable_answer(answer):
        sources = []

    else:
        # Step 9: Prepare source references
        sources = [
            {
                "filename": chunk["filename"],
                "page_number": chunk["page_number"],
                "chunk_id": chunk["chunk_id"],
                "score": chunk["score"]
            }
            for chunk in relevant_chunks
        ]

    # Step 10: Return final response
    return {
        "document_id": request.document_id,
        "question": question,
        "answer": answer,
        "sources": sources
    }