
import requests

API_BASE_URL = "http://127.0.0.1:8000"


def get_documents():
    try:
        response = requests.get(
            f"{API_BASE_URL}/api/documents/",
            timeout=30
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print(f"Error fetching documents: {error}")
        return []


def upload_document(uploaded_file):
    try:
        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }

        response = requests.post(
            f"{API_BASE_URL}/api/documents/upload",
            files=files,
            timeout=180
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        return {"error": str(error)}


def ask_question(document_id, question):
    try:
        response = requests.post(
            f"{API_BASE_URL}/api/chat/ask",
            json={
                "document_id": document_id,
                "question": question
            },
            timeout=180
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        return {"error": str(error)}


def get_suggested_questions(document_id):
    try:
        response = requests.get(
            f"{API_BASE_URL}/api/documents/{document_id}/suggested-questions",
            timeout=30
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        return {"error": str(error), "suggested_questions": []}


def get_document_preview_url(document_id):
    return (
        f"{API_BASE_URL}/api/documents/"
        f"{document_id}/preview"
    )


def delete_document(document_id):
    try:
        response = requests.delete(
            f"{API_BASE_URL}/api/documents/{document_id}",
            timeout=60
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        return {"error": str(error)}
