
@echo off
title Document Intelligence Launcher

echo ==========================================
echo    DOCUMENT INTELLIGENCE RAG APPLICATION
echo ==========================================
echo.

set "PROJECT_DIR=%~dp0"

echo Starting FastAPI Backend...
start "Document RAG Backend" /D "%PROJECT_DIR%" cmd /k "call venv\Scripts\activate.bat && uvicorn backend.main:app --reload"

echo Waiting for backend to initialize...
timeout /t 5 /nobreak >nul

echo Starting Streamlit Frontend...
start "Document RAG Frontend" /D "%PROJECT_DIR%" cmd /k "call venv\Scripts\activate.bat && streamlit run frontend/app.py"

echo.
echo Application startup commands sent!
echo Keep both server windows open.
echo.
pause
