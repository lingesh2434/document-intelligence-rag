import os

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()


# Create Gemini document embedding model
document_embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    task_type="RETRIEVAL_DOCUMENT"
)


# Create Gemini query embedding model
query_embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    task_type="RETRIEVAL_QUERY"
)


def generate_embeddings(chunks):
    """
    Convert document chunks into vectors.
    """

    texts = [chunk["text"] for chunk in chunks]

    vectors = document_embeddings.embed_documents(texts)

    return vectors


def generate_query_embedding(question):
    """
    Convert a user question into a vector.
    """

    vector = query_embeddings.embed_query(question)

    return vector