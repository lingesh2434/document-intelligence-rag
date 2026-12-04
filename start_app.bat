
@echo off
title Document Intelligence RAG

set "PROJECT_DIR=D:\Lingesh\VS Code\Projects\GEN AI\RAG Application\document_rag_app"
set "PYTHON=%PROJECT_DIR%\venv\Scripts\python.exe"

cd /d "%PROJECT_DIR%"

echo ========================================
echo     DOCUMENT INTELLIGENCE RAG
echo ========================================

if not exist "%PYTHON%" (
    echo ERROR: Python virtual environment not found!
    pause
    exit /b 1
)

echo.
echo Starting FastAPI Backend...

start "RAG Backend" "%PYTHON%" -m uvicorn backend.main:app --reload

timeout /t 3 /nobreak >nul

echo Starting Streamlit Frontend...

start "RAG Frontend" "%PYTHON%" -m streamlit run frontend/app.py --server.port 8502

echo.
echo ========================================
echo Application launch commands completed.
echo ========================================
echo Frontend: http://localhost:8502
echo Backend:  http://127.0.0.1:8000
echo ========================================

timeout /t 5
exit
