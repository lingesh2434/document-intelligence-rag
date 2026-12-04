
import mimetypes
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import FileResponse

from backend.database.operations import (
    create_document,
    delete_document,
    get_all_documents,
    get_document,
    get_suggested_questions,
    update_document_status,
)

from backend.services.ingestion import ingest_document
from backend.services.vector_store import delete_document_vectors


router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


# ==========================================
# UPLOAD DOCUMENT
# ==========================================

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is missing."
        )

    file_extension = Path(file.filename).suffix.lower()

    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are supported."
        )

    document_id = str(uuid4())
    file_path = UPLOAD_DIR / f"{document_id}{file_extension}"

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    try:
        # Save uploaded file
        with open(file_path, "wb") as uploaded_file:
            uploaded_file.write(content)

        # Save document metadata
        create_document(
            document_id=document_id,
            filename=file.filename,
            file_path=file_path
        )

        # Update document status
        update_document_status(
            document_id=document_id,
            status="processing"
        )

        # Process and index document
        result = ingest_document(
            file_path=file_path,
            document_id=document_id,
            filename=file.filename
        )

        # Mark document as indexed
        update_document_status(
            document_id=document_id,
            status="indexed",
            total_pages=result["total_pages"],
            total_chunks=result["total_chunks"]
        )

        return {
            "message": "Document uploaded and indexed successfully!",
            **result
        }

    except Exception as error:

        update_document_status(
            document_id=document_id,
            status="failed",
            error_message=str(error)
        )

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )

    finally:
        await file.close()


# ==========================================
# LIST DOCUMENTS
# ==========================================

@router.get("/")
def list_documents():

    documents = get_all_documents()

    return {
        "total_documents": len(documents),
        "documents": [
            {
                "document_id": document.document_id,
                "filename": document.filename,
                "status": document.status,
                "total_pages": document.total_pages,
                "total_chunks": document.total_chunks,
                "created_at": document.created_at
            }
            for document in documents
        ]
    }


# ==========================================
# GET SUGGESTED QUESTIONS
# ==========================================

@router.get("/{document_id}/suggested-questions")
def get_document_suggested_questions(document_id: str):

    document = get_document(document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    questions = get_suggested_questions(document_id)

    return {
        "document_id": document_id,
        "filename": document.filename,
        "total_questions": len(questions),
        "suggested_questions": questions
    }


# ==========================================
# PREVIEW DOCUMENT
# ==========================================

@router.get("/{document_id}/preview")
def preview_document(document_id: str):

    document = get_document(document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    file_path = Path(document.file_path).resolve()

    # Ensure the file belongs to uploads directory
    try:
        file_path.relative_to(UPLOAD_DIR.resolve())

    except ValueError:
        raise HTTPException(
            status_code=403,
            detail="Access to this file is not allowed."
        )

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded file not found."
        )

    media_type, _ = mimetypes.guess_type(file_path.name)

    return FileResponse(
        path=file_path,
        media_type=media_type or "application/octet-stream",
        headers={
            "Content-Disposition": "inline"
        }
    )


# ==========================================
# DELETE DOCUMENT
# ==========================================

@router.delete("/{document_id}")
def remove_document(document_id: str):

    # Step 1: Find document in SQLite
    document = get_document(document_id)

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    # Preserve document information before deletion
    filename = document.filename
    stored_file_path = document.file_path

    # Step 2: Validate the physical file path
    upload_root = UPLOAD_DIR.resolve()
    file_path = Path(stored_file_path).resolve()

    is_safe_path = False

    try:
        file_path.relative_to(upload_root)
        is_safe_path = True

    except ValueError:
        print(
            "WARNING: Stored file path is outside "
            "the current uploads directory:",
            file_path
        )

    # Step 3: Delete document vectors from Qdrant
    try:
        delete_document_vectors(document_id)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to delete document vectors: {str(error)}"
        )

    # Step 4: Delete SQLite metadata and suggested questions
    try:
        deleted_document = delete_document(document_id)

        if not deleted_document:
            raise HTTPException(
                status_code=500,
                detail="Unable to delete document metadata."
            )

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Unable to delete document metadata: {str(error)}"
        )

    # Step 5: Delete physical file only if its path is safe
    file_deleted = False

    if is_safe_path:

        try:
            if file_path.is_file():
                file_path.unlink()
                file_deleted = True

        except OSError as error:
            raise HTTPException(
                status_code=500,
                detail=(
                    "Database records deleted, "
                    f"but file cleanup failed: {str(error)}"
                )
            )

    else:
        print(
            "INFO: Skipping physical file deletion "
            "because the stored path is outdated."
        )

    # Step 6: Return deletion result
    return {
        "message": "Document deleted successfully!",
        "document_id": document_id,
        "filename": filename,
        "file_deleted": file_deleted
    }
