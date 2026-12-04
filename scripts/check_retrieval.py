from backend.services.retrieval import retrieve_relevant_chunks

# Test question
question = "What is this document about?"

# Use the same document ID used in test_vector_store.py
document_id = "test_document_001"

# Retrieve the top 3 relevant chunks
results = retrieve_relevant_chunks(
    question=question,
    document_id=document_id,
    top_k=3
)

print("Total chunks retrieved:", len(results))

print("\nRETRIEVED CHUNKS")
print("----------------")

for result in results:
    print("\nText:", result["text"])
    print("Filename:", result["filename"])
    print("Page:", result["page_number"])
    print("Score:", result["score"])