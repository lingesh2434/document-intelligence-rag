
from pathlib import Path

from backend.database.operations import save_suggested_questions
from backend.services.chunking import create_chunks
from backend.services.embeddings import generate_embeddings
from backend.services.extraction import extract_document_text
from backend.services.question_generator import generate_suggested_questions
from backend.services.vector_store import store_chunks


def ingest_document(file_path, document_id, filename):
    """
    Extract, chunk, embed and store a document.
    Generate and save suggested questions for the document.
    """

    file_path = Path(file_path)

    # Step 1: Extract document text
    extracted_pages = extract_document_text(file_path)

    if not extracted_pages:
        raise ValueError("No readable text found in the document.")

    # Step 2: Create chunks
    chunks = create_chunks(extracted_pages)

    if not chunks:
        raise ValueError("No chunks were created from the document.")

    # Step 3: Generate embeddings
    vectors = generate_embeddings(chunks)

    # Step 4: Store chunks in Qdrant
    store_chunks(
        chunks=chunks,
        vectors=vectors,
        document_id=document_id,
        filename=filename
    )

    # Step 5: Generate suggested questions
    suggested_questions = []

    try:
        suggested_questions = generate_suggested_questions(chunks)

        # Step 6: Save questions in SQLite
        save_suggested_questions(
            document_id=document_id,
            questions=suggested_questions
        )

        print(
            f"Saved {len(suggested_questions)} suggested questions."
        )

    except Exception as error:
        # Question generation failure should not fail document ingestion
        print(
            f"Suggested question generation failed: {error}"
        )

    # Step 7: Return ingestion details
    return {
        "document_id": document_id,
        "filename": filename,
        "total_pages": len(extracted_pages),
        "total_chunks": len(chunks),
        "suggested_questions": suggested_questions,
        "status": "indexed"
    }
