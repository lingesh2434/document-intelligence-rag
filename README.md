# Document Intelligence RAG

An AI-powered document intelligence application that allows users to upload documents, ask questions, and receive context-aware answers grounded strictly in the uploaded content.

Built using **Retrieval-Augmented Generation (RAG)**, Google Gemini, LangChain, Qdrant, FastAPI, and Streamlit.

## Overview

Understanding lengthy documents can be time-consuming. Document Intelligence RAG simplifies this process by allowing users to interact with their documents through a conversational AI interface.

The application extracts document content, converts it into searchable chunks, stores embeddings in a vector database, and retrieves relevant information to generate answers.

## Features

- **Multi-format document upload:** Supports PDF, DOCX, and TXT files.
- **Multiple document management:** Upload and manage multiple documents.
- **Document-specific retrieval:** Retrieves information from the selected document.
- **AI-powered question answering:** Generates answers using Google Gemini.
- **Strict document-grounded responses:** Answers are based on retrieved document content rather than unsupported assumptions.
- **Suggested questions:** Generates relevant questions based on uploaded documents.
- **Source references:** Displays source filenames and page references where available.
- **Document preview:** Preview supported PDF documents.
- **Document deletion:** Removes documents from the application and associated storage.
- **Dashboard:** Provides an overview of document activity.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit, Python, HTML, CSS |
| Backend | FastAPI |
| Programming Language | Python |
| LLM | Google Gemini |
| Embeddings | Google Gemini Embeddings |
| RAG Framework | LangChain |
| Vector Database | Qdrant |
| Metadata Database | SQLite |
| Document Processing | PyPDF, python-docx |

## Architecture and Workflow

1. **Document Upload:** The user uploads a PDF, DOCX, or TXT file.
2. **Text Extraction:** The application extracts the document's text.
3. **Chunking:** Extracted text is divided into smaller chunks.
4. **Embedding Generation:** Gemini embeddings convert text chunks into vector representations.
5. **Vector Storage:** Qdrant stores the embeddings and associated metadata.
6. **Question Processing:** The user submits a question through the Streamlit interface.
7. **Retrieval:** Relevant chunks are retrieved from the selected document.
8. **Answer Generation:** Gemini generates a response using the retrieved context.
9. **Source Attribution:** Relevant source information is displayed alongside the answer.

## Project Structure

```text
document_rag_app/
│
├── backend/
│   ├── database/
│   ├── routes/
│   ├── services/
│   └── main.py
│
├── frontend/
│   ├── pages/
│   ├── styles/
│   ├── api.py
│   ├── app.py
│   └── theme.py
│
├── scripts/
│
├── uploads/                 # Local uploaded documents
├── qdrant_db/               # Local vector database
│
├── .env.example
├── .gitignore
├── requirements.txt
└── start_app.bat
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd document_rag_app
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using the example configuration:

```powershell
Copy-Item .env.example .env
```

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Never upload your actual `.env` file or API key to GitHub.

### 6. Run the application

On Windows, execute:

```powershell
.\start_app.bat
```

The application starts the backend and frontend services.

## Application Access

- **Frontend:** http://localhost:8502
- **Backend API:** http://127.0.0.1:8000
- **Backend Health Check:** http://127.0.0.1:8000/health

## Data and Storage

The application uses:

- **Qdrant:** Stores document embeddings and searchable chunks.
- **SQLite:** Stores document metadata.
- **Uploads directory:** Stores uploaded document files.

These are local application data directories and are excluded from Git version control.

## Future Enhancements

- Document and image-based question answering.
- Voice-based interaction.
- Improved retrieval and ranking techniques.
- Enhanced document analysis and summarization.
- Additional document formats and processing capabilities.

## Project Status

The core application has been implemented and tested with PDF, DOCX, and TXT documents, including multi-document retrieval, document-specific question answering, source attribution, document preview, and deletion.

## Disclaimer

This application is intended for document understanding and information retrieval. AI-generated responses may contain errors and should be independently verified before making important decisions.

---

**Built with Python, RAG, and Generative AI.**