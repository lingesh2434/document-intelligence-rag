import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


# Create Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.2,
    max_output_tokens=512,
    timeout=120,
    max_retries=2
)


def generate_suggested_questions(document_chunks):
    """
    Generate 5 suggested questions from document content.
    """

    if not document_chunks:
        return []

    # Prepare document content
    context = ""

    for chunk in document_chunks:
        context += chunk["text"] + "\n\n"

    # Create prompt
    prompt = f"""
    You are a document-based question generator.

    RULES:
    1. Generate exactly 5 questions.
    2. Use ONLY the provided document content.
    3. Questions must be relevant to the document.
    4. Cover important topics, dates, amounts and conditions.
    5. Do not generate duplicate questions.
    6. Do not use outside knowledge.
    7. Return only the questions, one per line.
    8. Do not include numbering or explanations.

    DOCUMENT CONTENT:
    {context}

    SUGGESTED QUESTIONS:
    """

    # Generate questions using Gemini
    response = llm.invoke(prompt)

    # Extract response text
    content = response.content

    if isinstance(content, list):
        content = "\n".join(
            item["text"]
            for item in content
            if isinstance(item, dict) and item.get("type") == "text"
        )

    # Convert response into a list
    questions = [
        line.strip().lstrip("0123456789.-) ")
        for line in content.splitlines()
        if line.strip()
    ]

    return questions[:5]