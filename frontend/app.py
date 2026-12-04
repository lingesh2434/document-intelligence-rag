
import sys
from pathlib import Path

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from frontend.theme import load_theme

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Document Intelligence | AI Workspace",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_theme()


# ==========================================
# CUSTOM DESIGN SYSTEM
# ==========================================

st.html("""
<style>

/* ==========================================
   MAIN APPLICATION
========================================== */

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background: #020305 !important;
    color: #FFFFFF;
}

/* FIX: TOP SPACING */

[data-testid="stMainBlockContainer"],
.block-container {
    max-width: 1450px !important;
    padding-top: 5rem !important;
    padding-bottom: 3rem !important;
}

/* ==========================================
   BRAND HEADER
========================================== */

.brand-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 12px 0 25px;
    border-bottom: 1px solid #142333;
    margin-top: 12px;
    margin-bottom: 28px;
    width: 100%;
    box-sizing: border-box;
}

.brand-left {
    display: flex;
    align-items: center;
    gap: 13px;
}

.brand-icon {
    width: 46px;
    height: 46px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #071522;
    border: 1px solid #075B91;
    border-radius: 13px;
    font-size: 24px;
    box-shadow: 0 0 18px rgba(0,175,255,.2);
}

.brand-name {
    color: #FFFFFF;
    font-size: 17px;
    font-weight: 800;
    letter-spacing: 1px;
}

.brand-subtitle {
    color: #718397;
    font-size: 10px;
    letter-spacing: 2px;
    margin-top: 4px;
}

.brand-status {
    color: #00AFFF;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

/* ==========================================
   HERO SECTION
========================================== */

.hero-section {
    position: relative;
    overflow: hidden;
    background:
        radial-gradient(
            ellipse at 85% 15%,
            rgba(0,140,255,.22),
            transparent 42%
        ),
        linear-gradient(
            135deg,
            #080E18,
            #03060C 65%,
            #071321
        );
    border: 1px solid #123653;
    border-radius: 22px;
    padding: 55px 48px;
    margin-bottom: 35px;
    box-shadow:
        0 0 35px rgba(0,140,255,.09),
        inset 0 0 35px rgba(0,140,255,.03);
}

.hero-eyebrow {
    color: #00AFFF;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    margin-bottom: 20px;
}

.hero-title {
    color: #FFFFFF;
    font-size: clamp(38px, 5vw, 64px);
    font-weight: 850;
    line-height: 1.12;
    letter-spacing: -2px;
    margin: 0;
}

.hero-title span {
    color: #20AFFF;
    text-shadow:
        0 0 5px rgba(0,175,255,.18);
}

.hero-description {
    color: #929EAE;
    font-size: 15px;
    line-height: 1.8;
    max-width: 680px;
    margin-top: 22px;
}

.system-label {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    background: rgba(0,175,255,.07);
    border: 1px solid rgba(0,175,255,.3);
    border-radius: 30px;
    padding: 10px 16px;
    color: #8BD9FF;
    font-size: 11px;
    font-weight: 700;
    margin-top: 26px;
}

.system-dot {
    width: 7px;
    height: 7px;
    background: #00C8FF;
    border-radius: 50%;
    box-shadow: 0 0 12px #00AFFF;
}

/* ==========================================
   SECTION HEADINGS
========================================== */

.section-heading {
    color: #FFFFFF;
    font-size: 23px;
    font-weight: 750;
    margin: 10px 0 5px;
}

.section-description {
    color: #788596;
    font-size: 13px;
    margin-bottom: 20px;
}

/* ==========================================
   FEATURE CARDS
========================================== */

.feature-card {
    min-height: 185px;
    height: 100%;
    box-sizing: border-box;
    background: linear-gradient(
        145deg,
        #0B111B,
        #06090F
    );
    border: 1px solid #172B3D;
    border-radius: 17px;
    padding: 23px;
    transition: all .25s ease;
}

.feature-card:hover {
    border-color: #007DBB;
    transform: translateY(-4px);
    box-shadow: 0 0 22px rgba(0,175,255,.15);
}

.feature-icon {
    font-size: 27px;
    margin-bottom: 17px;
}

.feature-title {
    color: #F4F8FF;
    font-size: 17px;
    font-weight: 750;
    margin-bottom: 9px;
}

.feature-description {
    color: #8492A3;
    font-size: 13px;
    line-height: 1.65;
}

/* ==========================================
   NAVIGATION BUTTONS
========================================== */

[class*="st-key-home_"] button {
    background: #080F19 !important;
    color: #00AFFF !important;
    border: 1px solid #16466A !important;
    border-radius: 10px !important;
    font-weight: 650 !important;
    min-height: 43px;
    transition: all .2s ease;
}

[class*="st-key-home_"] button:hover {
    background: #00AFFF !important;
    color: #020305 !important;
    border-color: #00AFFF !important;
    box-shadow: 0 0 18px rgba(0,175,255,.3);
}

/* ==========================================
   TECHNOLOGY STRIP
========================================== */

.tech-strip {
    background: #070B11;
    border: 1px solid #142638;
    border-radius: 14px;
    padding: 20px 22px;
    margin-top: 30px;
}

.tech-label {
    color: #637488;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 13px;
}

.tech-items {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
}

.tech-item {
    background: #0B1420;
    border: 1px solid #1B344B;
    color: #A8C5DD;
    border-radius: 7px;
    padding: 7px 13px;
    font-size: 12px;
}

/* ==========================================
   FOOTER
========================================== */

.home-footer {
    border-top: 1px solid #142333;
    margin-top: 38px;
    padding-top: 20px;
    color: #566477;
    font-size: 11px;
    letter-spacing: 1px;
    text-align: center;
}

/* ==========================================
   RESPONSIVE DESIGN
========================================== */

@media (max-width: 768px) {

    [data-testid="stMainBlockContainer"],
    .block-container {
        padding-top: 3rem !important;
    }

    .hero-section {
        padding: 30px 22px;
    }

    .hero-title {
        font-size: 38px;
    }

    .brand-name {
        font-size: 13px;
    }

    .brand-status {
        font-size: 9px;
    }
}

</style>
""")


# ==========================================
# BRAND HEADER
# ==========================================

st.html("""
<div class="brand-header">

    <div class="brand-left">

        <div class="brand-icon">🧠</div>

        <div>
            <div class="brand-name">
                DOCUMENT INTELLIGENCE
            </div>

            <div class="brand-subtitle">
                AI DOCUMENT WORKSPACE
            </div>
        </div>

    </div>

    <div class="brand-status">
        ● INTELLIGENT WORKSPACE
    </div>

</div>
""")


# ==========================================
# HERO SECTION
# ==========================================

st.html("""
<div class="hero-section">

    <div class="hero-eyebrow">
        NEXT GENERATION DOCUMENT AI
    </div>

    <h1 class="hero-title">
        Knowledge begins<br>
        with <span>intelligence.</span>
    </h1>

    <div class="hero-description">
        Transform your documents into searchable knowledge.
        Upload files, explore information and get accurate,
        context-aware answers powered by artificial intelligence.
    </div>

    <div class="system-label">
        <span class="system-dot"></span>
        YOUR AI WORKSPACE IS READY
    </div>

</div>
""")


# ==========================================
# WORKSPACE SECTION
# ==========================================

st.html("""
<div class="section-heading">
    Explore your workspace
</div>

<div class="section-description">
    Everything you need to understand your documents.
</div>
""")


# ==========================================
# NAVIGATION CARDS
# ==========================================

col1, col2, col3 = st.columns(3, gap="medium")


# DOCUMENT LIBRARY

with col1:

    st.html("""
    <div class="feature-card">

        <div class="feature-icon">📂</div>

        <div class="feature-title">
            Document Library
        </div>

        <div class="feature-description">
            Upload, organize, preview and manage
            your PDF, DOCX and TXT documents.
        </div>

    </div>
    """)

    if st.button(
        "Explore Documents →",
        key="home_documents",
        use_container_width=True
    ):
        st.switch_page("pages/Documents.py")


# AI ASSISTANT

with col2:

    st.html("""
    <div class="feature-card">

        <div class="feature-icon">🧠</div>

        <div class="feature-title">
            AI Assistant
        </div>

        <div class="feature-description">
            Ask questions, explore document content
            and receive answers with source references.
        </div>

    </div>
    """)

    if st.button(
        "Open AI Assistant →",
        key="home_assistant",
        use_container_width=True
    ):
        st.switch_page("pages/AI_Assistant.py")


# ANALYTICS DASHBOARD

with col3:

    st.html("""
    <div class="feature-card">

        <div class="feature-icon">📊</div>

        <div class="feature-title">
            Analytics Dashboard
        </div>

        <div class="feature-description">
            Monitor your document library,
            indexing status and workspace activity.
        </div>

    </div>
    """)

    if st.button(
        "View Dashboard →",
        key="home_dashboard",
        use_container_width=True
    ):
        st.switch_page("pages/Dashboard.py")


# ==========================================
# TECHNOLOGY STACK
# ==========================================

st.html("""
<div class="tech-strip">

    <div class="tech-label">
        POWERED BY
    </div>

    <div class="tech-items">
        <span class="tech-item">Python</span>
        <span class="tech-item">Streamlit</span>
        <span class="tech-item">FastAPI</span>
        <span class="tech-item">LangChain</span>
        <span class="tech-item">Google Gemini</span>
        <span class="tech-item">Qdrant</span>
        <span class="tech-item">SQLite</span>
    </div>

</div>
""")


# ==========================================
# FOOTER
# ==========================================

st.html("""
<div class="home-footer">
    DOCUMENT INTELLIGENCE
    &nbsp;·&nbsp;
    BUILT FOR SMARTER DOCUMENT DISCOVERY
</div>
""")
