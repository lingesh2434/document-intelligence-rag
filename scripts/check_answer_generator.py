from backend.services.answer_generator import generate_answer

# Sample document content
retrieved_chunks = [
    {
        "text": "Each party shall protect confidential information received from the other party and use it only to perform obligations under this agreement. This obligation continues for two years after the agreement ends.",
        "filename": "sample_agreement.pdf",
        "page_number": 1
    }
]

# Ask a question about the document
question = "How long does the confidentiality obligation continue?"

# Generate the answer using Gemini
answer = generate_answer(question, retrieved_chunks)

print("\nGEMINI ANSWER")
print("--------------------")

if isinstance(answer, list):
    for item in answer:
        if isinstance(item, dict) and item.get("type") == "text":
            print(item["text"])
else:
    print(answer)