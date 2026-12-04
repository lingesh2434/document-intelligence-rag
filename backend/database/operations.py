
from sqlalchemy.orm import Session

from backend.database.connection import SessionLocal
from backend.database.models import Document, SuggestedQuestion

# ==========================================
# CREATE DOCUMENT
# ==========================================

def create_document(document_id, filename, file_path):
    db: Session = SessionLocal()

    try:
        document = Document(
            document_id=document_id,
            filename=filename,
            file_path=str(file_path),
            status="uploaded"
        )

        db.add(document)
        db.commit()
        db.refresh(document)

        return document

    finally:
        db.close()


# ==========================================
# UPDATE DOCUMENT STATUS
# ==========================================

def update_document_status(
    document_id,
    status,
    total_pages=None,
    total_chunks=None,
    error_message=None
):
    db: Session = SessionLocal()

    try:
        document = (
            db.query(Document)
            .filter(Document.document_id == document_id)
            .first()
        )

        if not document:
            return None

        document.status = status

        if total_pages is not None:
            document.total_pages = total_pages

        if total_chunks is not None:
            document.total_chunks = total_chunks

        if error_message is not None:
            document.error_message = error_message

        db.commit()
        db.refresh(document)

        return document

    finally:
        db.close()


# ==========================================
# GET ONE DOCUMENT
# ==========================================

def get_document(document_id):
    db: Session = SessionLocal()

    try:
        return (
            db.query(Document)
            .filter(Document.document_id == document_id)
            .first()
        )

    finally:
        db.close()


# ==========================================
# GET ALL DOCUMENTS
# ==========================================

def get_all_documents():
    db: Session = SessionLocal()

    try:
        return (
            db.query(Document)
            .order_by(Document.created_at.desc())
            .all()
        )

    finally:
        db.close()


# ==========================================
# SAVE SUGGESTED QUESTIONS
# ==========================================

def save_suggested_questions(document_id, questions):
    db: Session = SessionLocal()

    try:
        # Remove previously saved questions
        db.query(SuggestedQuestion).filter(
            SuggestedQuestion.document_id == document_id
        ).delete(synchronize_session=False)

        # Save the new questions
        for question in questions:
            if question and question.strip():
                db.add(
                    SuggestedQuestion(
                        document_id=document_id,
                        question=question.strip()
                    )
                )

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


# ==========================================
# GET SUGGESTED QUESTIONS
# ==========================================

def get_suggested_questions(document_id):
    db: Session = SessionLocal()

    try:
        questions = (
            db.query(SuggestedQuestion)
            .filter(SuggestedQuestion.document_id == document_id)
            .order_by(SuggestedQuestion.id.asc())
            .all()
        )

        return [item.question for item in questions]

    finally:
        db.close()


# ==========================================
# DELETE DOCUMENT AND METADATA
# ==========================================

def delete_document(document_id):
    db: Session = SessionLocal()

    try:
        document = (
            db.query(Document)
            .filter(Document.document_id == document_id)
            .first()
        )

        if not document:
            return None

        # Preserve file path before deleting the database record
        deleted_document = {
            "document_id": document.document_id,
            "filename": document.filename,
            "file_path": document.file_path
        }

        # Delete suggested questions first
        db.query(SuggestedQuestion).filter(
            SuggestedQuestion.document_id == document_id
        ).delete(synchronize_session=False)

        # Delete document metadata
        db.delete(document)

        db.commit()

        return deleted_document

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
