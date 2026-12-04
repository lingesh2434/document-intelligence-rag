from backend.services.question_generator import generate_suggested_questions

# Sample document content
document_chunks = [
    {
        "text": """
        6. Confidentiality

        Each party shall protect confidential information
        received from the other party and use it only to
        perform obligations under this agreement.

        This obligation continues for two years after
        the agreement ends.
        """
    }
]


# Generate suggested questions
questions = generate_suggested_questions(document_chunks)


# Display questions
print("\nSUGGESTED QUESTIONS")
print("-------------------")

for question in questions:
    print("-", question)