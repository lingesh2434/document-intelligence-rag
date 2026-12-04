
from pathlib import Path

import streamlit as st


def load_theme():
    """Load the shared application stylesheet."""

    css_path = (
        Path(__file__).resolve().parent
        / "styles"
        / "style.css"
    )

    if not css_path.is_file():
        st.error(
            f"Theme stylesheet not found: {css_path}"
        )
        return

    try:
        css = css_path.read_text(encoding="utf-8")

        st.markdown(
            f"<style>\n{css}\n</style>",
            unsafe_allow_html=True
        )

    except OSError as error:
        st.error(f"Unable to load application theme: {error}")
