
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.sql import func

from backend.database.connection import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    document_id = Column(
        String,
        unique=True,
        nullable=False,
        index=True
    )

    filename = Column(String, nullable=False)

    file_path = Column(String, nullable=False)

    status = Column(
        String,
        default="uploaded",
        nullable=False
    )

    total_pages = Column(Integer, default=0)

    total_chunks = Column(Integer, default=0)

    error_message = Column(String, nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


class SuggestedQuestion(Base):
    __tablename__ = "suggested_questions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    document_id = Column(
        String,
        ForeignKey("documents.document_id"),
        nullable=False,
        index=True
    )

    question = Column(
        String,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
