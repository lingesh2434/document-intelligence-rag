
import sys
from pathlib import Path

import streamlit as st

from frontend.theme import load_theme

# --------------------------------------------------
# PROJECT PATH
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


# --------------------------------------------------
# API IMPORTS
# --------------------------------------------------

from frontend.api import ask_question, get_documents, get_suggested_questions

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Assistant | Document Intelligence",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_theme()

st.title("AI Assistant")

st.caption(
    "Your intelligent document companion. "
    "Ask questions and explore information from your documents."
)

st.divider()


# --------------------------------------------------
# SOURCE DEDUPLICATION
# --------------------------------------------------

def get_unique_sources(sources):
    """Return unique filename and page combinations."""

    unique_sources = []
    seen = set()

    for source in sources:
        filename = source.get("filename", "Unknown document")
        page_number = source.get("page_number", "N/A")

        key = (filename, page_number)

        if key not in seen:
            seen.add(key)
            unique_sources.append({
                "filename": filename,
                "page_number": page_number
            })

    return unique_sources


def display_sources(sources):
    """Display unique source references."""

    unique_sources = get_unique_sources(sources)

    if not unique_sources:
        st.caption("No source references available.")
        return

    for source in unique_sources:
        st.markdown(
            f"📄 **{source['filename']}** "
            f"— Page {source['page_number']}"
        )


# --------------------------------------------------
# FETCH DOCUMENTS
# --------------------------------------------------

with st.spinner("Loading your document library..."):
    response = get_documents()

if isinstance(response, dict):
    if "error" in response:
        st.error(f"Unable to load documents: {response['error']}")
        st.stop()

    documents = response.get("documents", [])
else:
    documents = response

if not isinstance(documents, list):
    st.error("Unexpected response received from the document API.")
    st.stop()


# Only indexed documents can be selected
indexed_documents = [
    document
    for document in documents
    if document.get("status") == "indexed"
]


# --------------------------------------------------
# DOCUMENT SELECTION
# --------------------------------------------------

st.subheader("Document Workspace")

if not indexed_documents:
    st.warning(
        "No indexed documents are available yet. "
        "Please upload and process a document first."
    )

    if st.button("Refresh Document Library"):
        st.rerun()

    st.stop()


document_options = {
    (
        f"{document['filename']} "
        f"({document['document_id'][:8]})"
    ): document["document_id"]
    for document in indexed_documents
}

selected_document = st.selectbox(
    "Select a document to begin",
    options=list(document_options.keys()),
    help="Choose the document you want the AI assistant to search."
)

selected_document_id = document_options[selected_document]


# --------------------------------------------------
# DOCUMENT INFORMATION
# --------------------------------------------------

selected_document_data = next(
    document
    for document in indexed_documents
    if document["document_id"] == selected_document_id
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Document Status",
        selected_document_data.get("status", "Unknown").title()
    )

with col2:
    st.metric(
        "Total Pages",
        selected_document_data.get("total_pages") or 0
    )

with col3:
    st.metric(
        "Indexed Chunks",
        selected_document_data.get("total_chunks") or 0
    )

st.divider()


# --------------------------------------------------
# CHAT HISTORY INITIALIZATION
# --------------------------------------------------

if "document_chats" not in st.session_state:
    st.session_state.document_chats = {}

if selected_document_id not in st.session_state.document_chats:
    st.session_state.document_chats[selected_document_id] = []

chat_history = st.session_state.document_chats[selected_document_id]


# --------------------------------------------------
# SUGGESTED QUESTIONS
# --------------------------------------------------

st.subheader("Suggested Questions")

with st.spinner("Loading document-based questions..."):
    question_response = get_suggested_questions(selected_document_id)

suggested_questions = []

if isinstance(question_response, dict):
    if "error" in question_response:
        st.caption("Unable to load suggested questions right now.")
    else:
        suggested_questions = question_response.get(
            "suggested_questions", []
        )

if suggested_questions:

    st.caption(
        "Choose a question to ask the AI assistant."
    )

    # Display questions in two columns
    question_columns = st.columns(2)

    for index, question in enumerate(suggested_questions):

        with question_columns[index % 2]:

            if st.button(
                question,
                key=f"suggested_question_{selected_document_id}_{index}",
                use_container_width=True
            ):
                st.session_state.pending_question = question
                st.rerun()

else:
    st.info(
        "No suggested questions are available for this document yet. "
        "Upload a new document after question generation is enabled."
    )


st.divider()


# --------------------------------------------------
# CHAT ACTIONS
# --------------------------------------------------

st.subheader("Chat with Your Documents")

header_col1, header_col2 = st.columns([5, 1])

with header_col1:
    st.caption(
        f"Currently chatting with: **{selected_document_data['filename']}**"
    )

with header_col2:
    if st.button(
        "Clear Chat",
        use_container_width=True
    ):
        st.session_state.document_chats[selected_document_id] = []
        st.rerun()


# --------------------------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------------------------

if not chat_history:

    with st.container(border=True):

        st.markdown("### Welcome to your AI workspace")

        st.write(
            "Ask a question about the selected document. "
            "The assistant will search its contents and provide "
            "an answer with source references when available."
        )

        st.caption(
            "Answers are based on the selected uploaded document."
        )


for message in chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        sources = message.get("sources", [])

        if message["role"] == "assistant" and sources:

            with st.expander("View Sources"):
                display_sources(sources)


# --------------------------------------------------
# USER QUESTION
# --------------------------------------------------

# Suggested question takes priority over chat input
pending_question = st.session_state.pop(
    "pending_question",
    None
)

user_question = pending_question or st.chat_input(
    "Ask anything about your selected document..."
)


# --------------------------------------------------
# PROCESS QUESTION
# --------------------------------------------------

if user_question:

    user_question = user_question.strip()

    if user_question:

        # Save user message
        chat_history.append({
            "role": "user",
            "content": user_question
        })

        # Display user message
        with st.chat_message("user"):
            st.markdown(user_question)

        # Generate assistant response
        with st.chat_message("assistant"):

            with st.spinner(
                "Searching document and generating your answer..."
            ):

                try:

                    result = ask_question(
                        document_id=selected_document_id,
                        question=user_question
                    )

                except Exception as error:

                    result = {
                        "error": str(error)
                    }

            # Handle API errors
            if not isinstance(result, dict) or "error" in result:

                error_message = (
                    result.get("error", "Unexpected API response.")
                    if isinstance(result, dict)
                    else "Unexpected API response."
                )

                st.error(
                    f"Unable to generate an answer: {error_message}"
                )

            else:

                answer = result.get(
                    "answer",
                    "No answer was received from the assistant."
                )

                sources = result.get("sources", [])

                # Display answer
                st.markdown(answer)

                # Display source references
                if sources:

                    with st.expander("View Sources"):
                        display_sources(sources)

                # Save assistant response
                chat_history.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

        # Refresh conversation
        st.rerun()
