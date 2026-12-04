from backend.services.answer_generator import generate_answer
from backend.services.relevance import check_relevance, filter_relevant_chunks
from backend.services.retrieval import retrieve_relevant_chunks

# Step 1: User question
question = "What does the confidentiality clause say?"

# Step 2: Document ID
document_id = "test_document_001"


# Step 3: Retrieve Top 3 chunks
retrieved_chunks = retrieve_relevant_chunks(
    question=question,
    document_id=document_id,
    top_k=3
)


print("\nRETRIEVAL RESULTS")
print("-------------------------")
print("Total chunks retrieved:", len(retrieved_chunks))


# Step 4: Validate relevance
relevant_chunks = filter_relevant_chunks(retrieved_chunks)

print("Relevant chunks:", len(relevant_chunks))


# Step 5: Generate answer only if relevant information exists
if check_relevance(retrieved_chunks):

    answer = generate_answer(question, relevant_chunks)

else:

    answer = (
        "This question is unrelated to the uploaded documents. "
        "I cannot answer it."
    )


# Step 6: Display final answer
print("\nFINAL GEMINI ANSWER")
print("-------------------------")
print(answer)