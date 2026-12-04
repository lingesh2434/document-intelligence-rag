def create_chunks(extracted_pages, chunk_size=1000, overlap=150):
    """
    Divide extracted document text into smaller chunks.
    """

    chunks = []

    for page in extracted_pages:

        page_number = page["page_number"]
        text = page["text"]

        # Remove unnecessary spaces
        text = text.strip()

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            chunks.append({
                "chunk_id": len(chunks) + 1,
                "page_number": page_number,
                "text": chunk_text
            })

            # Move forward with overlap
            start += chunk_size - overlap

    return chunks