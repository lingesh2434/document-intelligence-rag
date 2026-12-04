
from fastapi import FastAPI

# Import database connection and models
from backend.database.connection import Base, engine
from backend.database.models import Document, SuggestedQuestion
from backend.routes.chat import router as chat_router

# Import routers
from backend.routes.documents import router as documents_router

# Create database tables if they don't exist
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="Document Intelligence RAG",
    description="A document-based AI question-answering application",
    version="1.0.0"
)

# Register routes
app.include_router(documents_router)
app.include_router(chat_router)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Document Intelligence RAG API is running!",
        "status": "success"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Document Intelligence RAG"
    }