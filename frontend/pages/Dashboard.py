
import sys
from pathlib import Path

import streamlit as st

# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# PAGE CONFIGURATION
# Must be before other Streamlit commands
# --------------------------------------------------

st.set_page_config(
    page_title="Dashboard | Document Intelligence",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# SHARED THEME
# --------------------------------------------------

from frontend.theme import load_theme

load_theme()


# --------------------------------------------------
# API IMPORTS
# --------------------------------------------------

from frontend.api import get_documents

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("Dashboard")

st.caption(
    "Your intelligent document workspace. "
    "Manage, monitor, and explore your documents."
)

st.divider()


# --------------------------------------------------
# FETCH DOCUMENTS
# --------------------------------------------------

try:
    response = get_documents()

    if isinstance(response, dict):
        documents = response.get("documents", [])
        if "error" in response:
            st.error(response["error"])
            documents = []
    else:
        documents = response or []

except Exception as error:
    st.error(f"Unable to connect to the document service: {error}")
    documents = []


# --------------------------------------------------
# DOCUMENT STATISTICS
# --------------------------------------------------

total_documents = len(documents)

indexed_documents = sum(
    1 for doc in documents
    if doc.get("status") == "indexed"
)

processing_documents = sum(
    1 for doc in documents
    if doc.get("status") in ["processing", "uploaded"]
)

failed_documents = sum(
    1 for doc in documents
    if doc.get("status") == "failed"
)


# --------------------------------------------------
# WORKSPACE OVERVIEW
# --------------------------------------------------

st.subheader("Workspace Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Documents",
        value=total_documents
    )

with col2:
    st.metric(
        label="Indexed Documents",
        value=indexed_documents
    )

with col3:
    st.metric(
        label="Processing",
        value=processing_documents
    )

with col4:
    st.metric(
        label="Failed Documents",
        value=failed_documents
    )


st.divider()


# --------------------------------------------------
# RECENT DOCUMENTS
# --------------------------------------------------

st.subheader("Recent Documents")

if documents:

    for index, document in enumerate(documents[:5], start=1):

        filename = document.get("filename", "Untitled document")
        status = document.get("status", "unknown")
        pages = document.get("total_pages") or 0
        chunks = document.get("total_chunks") or 0

        with st.container(border=True):

            col1, col2 = st.columns([3, 1])

            with col1:
                st.markdown(f"**📄 {filename}**")

            with col2:

                if status == "indexed":
                    st.success("● Indexed")

                elif status == "failed":
                    st.error("● Failed")

                elif status in ["processing", "uploaded"]:
                    st.info("● Processing")

                else:
                    st.write(status.capitalize())

            detail1, detail2, detail3 = st.columns(3)

            with detail1:
                st.caption("PAGES")
                st.write(pages)

            with detail2:
                st.caption("CHUNKS")
                st.write(chunks)

            with detail3:
                st.caption("DOCUMENT")
                st.write(f"#{index:02d}")

else:
    st.info(
        "No documents uploaded yet. "
        "Visit the Documents page to upload your first file."
    )


st.divider()


# --------------------------------------------------
# GETTING STARTED
# --------------------------------------------------

st.subheader("Getting Started")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("### 01 · Upload")
    st.write(
        "Upload PDF, DOCX, or TXT documents "
        "to your document library."
    )

with col2:
    st.markdown("### 02 · Process")
    st.write(
        "Your documents are extracted, "
        "split into chunks, and indexed."
    )

with col3:
    st.markdown("### 03 · Ask AI")
    st.write(
        "Ask questions and receive "
        "document-grounded answers with sources."
    )
