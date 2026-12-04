
import sys
from pathlib import Path

import streamlit as st

# ==========================================
# PROJECT PATH
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# ==========================================
# IMPORTS
# ==========================================

from frontend.api import (
    delete_document,
    get_document_preview_url,
    get_documents,
    upload_document,
)
from frontend.theme import load_theme

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Documents | Document Intelligence",
    page_icon="📄",
    layout="wide"
)

load_theme()


# ==========================================
# MIDNIGHT PRO BUTTON STYLING
# ==========================================

st.markdown("""
<style>

/* ==========================================
   GENERAL BUTTON STYLE
========================================== */

.stButton button,
.stLinkButton a {
    border-radius: 12px !important;
    font-weight: 600 !important;
    transition: all 0.25s ease-in-out !important;
}


/* ==========================================
   UPLOAD BUTTON - BLUE GRADIENT
========================================== */

.st-key-upload_process_documents button {
    background: linear-gradient(
        135deg,
        #2563EB 0%,
        #1D4ED8 55%,
        #172554 100%
    ) !important;

    color: #FFFFFF !important;
    border: 1px solid #3B82F6 !important;

    box-shadow:
        0 2px 8px rgba(37, 99, 235, 0.18) !important;
}

.st-key-upload_process_documents button:hover {
    background: linear-gradient(
        135deg,
        #3B82F6 0%,
        #2563EB 55%,
        #1E40AF 100%
    ) !important;

    border-color: #60A5FA !important;
    color: #FFFFFF !important;

    box-shadow:
        0 3px 10px rgba(37, 99, 235, 0.25) !important;

    transform: translateY(-1px);
}


/* ==========================================
   PREVIEW DOCUMENT - DARK BLUE CARD
========================================== */

[class*="st-key-preview_document_"] a {
    background: #080B11 !important;
    color: #60A5FA !important;
    border: 1px solid #263D5C !important;
    border-radius: 14px !important;
    font-weight: 500 !important;
    box-shadow: none !important;

    transition: all 0.25s ease-in-out !important;
}

[class*="st-key-preview_document_"] a:hover {
    background: #101B2B !important;
    color: #93C5FD !important;
    border-color: #3B82F6 !important;

    box-shadow:
        0 0 8px rgba(59, 130, 246, 0.35),
        0 0 16px rgba(59, 130, 246, 0.18) !important;

    transform: translateY(-1px);
}


/* ==========================================
   DELETE DOCUMENT - DARK RED CARD
========================================== */

[class*="st-key-delete_document_"] button {
    background: #080B11 !important;
    color: #F87171 !important;
    border: 1px solid #512B32 !important;
    border-radius: 14px !important;
    font-weight: 500 !important;
    box-shadow: none !important;

    transition: all 0.25s ease-in-out !important;
}

[class*="st-key-delete_document_"] button:hover {
    background: #211216 !important;
    color: #FCA5A5 !important;
    border-color: #DC2626 !important;

    box-shadow:
        0 0 8px rgba(239, 68, 68, 0.35),
        0 0 16px rgba(239, 68, 68, 0.18) !important;

    transform: translateY(-1px);
}


/* ==========================================
   CONFIRM DELETE - DARK RED CARD
========================================== */

[class*="st-key-confirm_delete_"] button {
    background: #171014 !important;
    color: #F87171 !important;
    border: 1px solid #512B32 !important;
    border-radius: 12px !important;
    font-weight: 600 !important;
    box-shadow: none !important;

    transition: all 0.25s ease-in-out !important;
}

[class*="st-key-confirm_delete_"] button:hover {
    background: #211216 !important;
    color: #FCA5A5 !important;
    border-color: #DC2626 !important;

    box-shadow:
        0 0 8px rgba(239, 68, 68, 0.35),
        0 0 16px rgba(239, 68, 68, 0.18) !important;
}


/* ==========================================
   CANCEL BUTTON
========================================== */

[class*="st-key-cancel_"] button {
    background: #171A22 !important;
    color: #D1D5DB !important;
    border: 1px solid #383D49 !important;
    border-radius: 12px !important;
    box-shadow: none !important;
}

[class*="st-key-cancel_"] button:hover {
    background: #242936 !important;
    border-color: #8B7CF6 !important;
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("Documents")

st.caption(
    "Upload, organize, preview, and manage your "
    "documents in one intelligent workspace."
)

st.divider()


# ==========================================
# UPLOAD SECTION
# ==========================================

st.subheader("Upload Documents")

st.write(
    "Add PDF, DOCX, or TXT files to make them "
    "searchable and ready for AI-powered question answering."
)

uploaded_files = st.file_uploader(
    "Choose your documents",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True,
    help="Supported formats: PDF, DOCX, and TXT."
)


if uploaded_files:

    st.markdown("#### Selected Files")

    total_size = sum(file.size for file in uploaded_files)

    for file in uploaded_files:
        st.write(f"📄 {file.name}")

    col1, col2 = st.columns(2)

    with col1:
        st.caption("SELECTED DOCUMENTS")
        st.write(len(uploaded_files))

    with col2:
        st.caption("TOTAL FILE SIZE")
        st.write(f"{total_size / (1024 * 1024):.2f} MB")

    if st.button(
        "Upload and Process Documents",
        key="upload_process_documents",
        type="primary",
        use_container_width=True
    ):

        successful_uploads = 0
        failed_uploads = 0

        progress_bar = st.progress(0)

        for index, file in enumerate(uploaded_files):

            with st.spinner(f"Processing {file.name}..."):

                try:
                    result = upload_document(file)

                    if not isinstance(result, dict):
                        st.error(
                            f"{file.name}: Unexpected API response."
                        )
                        failed_uploads += 1

                    elif result.get("error"):
                        st.error(
                            f"{file.name}: {result['error']}"
                        )
                        failed_uploads += 1

                    else:
                        st.success(
                            f"{file.name} uploaded successfully!"
                        )
                        successful_uploads += 1

                except Exception as error:
                    st.error(
                        f"Could not upload {file.name}: {error}"
                    )
                    failed_uploads += 1

            progress_bar.progress(
                (index + 1) / len(uploaded_files)
            )

        st.divider()

        if successful_uploads:
            st.success(
                f"{successful_uploads} document(s) uploaded successfully."
            )

        if failed_uploads:
            st.warning(
                f"{failed_uploads} document(s) could not be uploaded."
            )

        st.rerun()


st.divider()


# ==========================================
# FETCH DOCUMENTS
# ==========================================

st.subheader("Document Library")

st.write(
    "View, preview, and manage your uploaded documents."
)

try:
    response = get_documents()

    if isinstance(response, dict):
        documents = response.get("documents", [])

    elif isinstance(response, list):
        documents = response

    else:
        documents = []

except Exception as error:

    documents = []

    st.error(
        f"Unable to load documents: {error}"
    )


# ==========================================
# LIBRARY STATISTICS
# ==========================================

if documents:

    total_documents = len(documents)

    indexed_documents = sum(
        1 for doc in documents
        if doc.get("status") == "indexed"
    )

    processing_documents = sum(
        1 for doc in documents
        if doc.get("status") in ["uploaded", "processing"]
    )

    failed_documents = sum(
        1 for doc in documents
        if doc.get("status") == "failed"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total", total_documents)

    with col2:
        st.metric("Indexed", indexed_documents)

    with col3:
        st.metric("Processing", processing_documents)

    with col4:
        st.metric("Failed", failed_documents)

    st.divider()


    # ======================================
    # DOCUMENT CARDS
    # ======================================

    for index, document in enumerate(documents, start=1):

        document_id = document.get("document_id")

        filename = document.get(
            "filename",
            "Unnamed document"
        )

        status = document.get(
            "status",
            "unknown"
        )

        total_pages = document.get("total_pages") or 0
        total_chunks = document.get("total_chunks") or 0

        status_details = {
            "indexed": ("🟢", "Indexed"),
            "processing": ("🟡", "Processing"),
            "uploaded": ("🔵", "Uploaded"),
            "failed": ("🔴", "Failed")
        }

        status_icon, status_label = status_details.get(
            status,
            ("⚪", status.capitalize())
        )

        with st.container(border=True):

            col_title, col_status = st.columns([4, 1])

            with col_title:
                st.markdown(f"**📄 {filename}**")

            with col_status:
                st.write(f"{status_icon} {status_label}")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.caption("PAGES")
                st.markdown(f"**{total_pages}**")

            with col2:
                st.caption("CHUNKS")
                st.markdown(f"**{total_chunks}**")

            with col3:
                st.caption("DOCUMENT")
                st.markdown(f"**#{index:02d}**")

            if status == "failed":

                error_message = document.get("error_message")

                if error_message:
                    st.error(error_message)


            # ==================================
            # PREVIEW DOCUMENT
            # ==================================

            if status == "indexed" and document_id:

                preview_url = get_document_preview_url(document_id)

                st.link_button(
                    "📄 Preview Document",
                    url=preview_url,
                    key=f"preview_document_{document_id}",
                    use_container_width=True
                )


            # ==================================
            # DELETE DOCUMENT
            # ==================================

            if document_id:

                if st.button(
                    "🗑️ Delete Document",
                    key=f"delete_document_{document_id}",
                    use_container_width=True
                ):

                    st.session_state[
                        "confirm_delete_id"
                    ] = document_id

                if st.session_state.get(
                    "confirm_delete_id"
                ) == document_id:

                    st.warning(
                        f"Are you sure you want to delete "
                        f"'{filename}'? This action cannot be undone."
                    )

                    confirm_col, cancel_col = st.columns(2)

                    with confirm_col:

                        if st.button(
                            "Yes, Delete",
                            key=f"confirm_delete_{document_id}",
                            type="primary",
                            use_container_width=True
                        ):

                            with st.spinner("Deleting document..."):

                                result = delete_document(document_id)

                            if (
                                isinstance(result, dict)
                                and not result.get("error")
                            ):

                                st.session_state.pop(
                                    "confirm_delete_id",
                                    None
                                )

                                st.success(
                                    f"{filename} deleted successfully!"
                                )

                                st.rerun()

                            else:

                                error_message = (
                                    result.get("error", "Unknown error")
                                    if isinstance(result, dict)
                                    else "Unexpected API response."
                                )

                                st.error(
                                    f"Unable to delete document: "
                                    f"{error_message}"
                                )

                    with cancel_col:

                        if st.button(
                            "Cancel",
                            key=f"cancel_{document_id}",
                            use_container_width=True
                        ):

                            st.session_state.pop(
                                "confirm_delete_id",
                                None
                            )

                            st.rerun()

else:

    st.info(
        "Your document library is empty. "
        "Upload your first PDF, DOCX, or TXT document "
        "to get started."
    )


# ==========================================
# SUPPORTED FORMATS
# ==========================================

st.divider()

st.subheader("Supported File Formats")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### 📕 PDF")
        st.caption("Portable Document Format")

with col2:
    with st.container(border=True):
        st.markdown("### 📝 DOCX")
        st.caption("Microsoft Word Documents")

with col3:
    with st.container(border=True):
        st.markdown("### 📃 TXT")
        st.caption("Plain Text Documents")
