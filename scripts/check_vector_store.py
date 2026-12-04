import glob
import os

from backend.services.chunking import create_chunks
from backend.services.embeddings import generate_embeddings
from backend.services.extraction import extract_text_from_pdf
from backend.services.vector_store import client, create_collection, store_chunks

try:
    # Find an uploaded PDF
    pdf_files = glob.glob("uploads/*.pdf")

    if not pdf_files:
        raise FileNotFoundError("No PDF found in uploads folder.")

    pdf_path = pdf_files[0]
    filename = os.path.basename(pdf_path)

    # Step 1: Extract text
    pages = extract_text_from_pdf(pdf_path)
    print("Text extracted:", len(pages), "pages")

    # Step 2: Create chunks
    chunks = create_chunks(pages)
    print("Chunks created:", len(chunks))

    # Step 3: Generate Gemini embeddings
    vectors = generate_embeddings(chunks)
    print("Embeddings generated:", len(vectors))

    # Step 4: Create Qdrant collection with the correct vector dimension
    vector_size = len(vectors[0])
    create_collection(vector_size)

    print("Vector dimension:", vector_size)

    # Step 5: Store in Qdrant
    store_chunks(
        chunks,
        vectors,
        "test_document_001",
        filename
    )

    print("SUCCESS: Document stored in Qdrant!")

finally:
    client.close()