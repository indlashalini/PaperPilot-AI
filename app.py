import streamlit as st

from document_processor import extract_text, get_document_stats
from ai_engine import (
    summarize_document,
    answer_question,
    extract_key_points,
)
from database import (
    initialize_database,
    save_document,
    get_documents,
    delete_document,
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="PaperPilot AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp,
    [data-testid="stAppViewContainer"] {
        background: #f6faf8;
    }

    /* Main content: readable dark text */
    [data-testid="stMain"],
    [data-testid="stMain"] p,
    [data-testid="stMain"] li,
    [data-testid="stMain"] label,
    [data-testid="stMain"] [data-testid="stMarkdownContainer"] {
        color: #263b33;
        opacity: 1;
    }

    [data-testid="stMain"] h1,
    [data-testid="stMain"] h2,
    [data-testid="stMain"] h3,
    [data-testid="stMain"] h4 {
        color: #173d32 !important;
        font-weight: 700 !important;
        opacity: 1 !important;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1250px;
    }

    /* Hero banner - selectors intentionally override global heading rules */
    [data-testid="stMain"] .hero {
        background: linear-gradient(120deg, #103b31 0%, #18785f 100%) !important;
        padding: 30px;
        border-radius: 18px;
        color: #ffffff !important;
        margin-bottom: 24px;
    }

    [data-testid="stMain"] .hero h1 {
        color: #ffffff !important;
        font-size: 34px;
        line-height: 1.25;
        margin: 0 0 8px 0;
        font-weight: 700 !important;
    }

    [data-testid="stMain"] .hero p {
        color: #e3f3ec !important;
        font-size: 14px;
        margin: 0;
    }

    /* Metric cards */
    .metric-card {
        background: #ffffff;
        padding: 20px;
        border-radius: 14px;
        border: 1px solid #e5eee9;
    }

    .metric-card h2 {
        color: #147457 !important;
        margin: 0;
        font-size: 27px;
    }

    .metric-card p {
        color: #52675d !important;
        font-size: 12px;
        margin-bottom: 0;
    }

    .section-title {
        color: #173d32 !important;
        font-size: 21px;
        font-weight: 700;
        margin-top: 20px;
    }

    /* Buttons */
    .stButton > button {
        background: #167b60;
        color: #ffffff !important;
        border: none;
        border-radius: 9px;
        padding: 9px 18px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background: #105c48;
        color: #ffffff !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #102b26;
    }

    [data-testid="stSidebar"] * {
        color: #ffffff;
    }

    /* Form fields */
    [data-testid="stMain"] input,
    [data-testid="stMain"] textarea {
        color: #263b33 !important;
        background: #ffffff !important;
    }

    /* Expanders */
    [data-testid="stMain"] [data-testid="stExpander"] {
        background: #ffffff;
        border: 1px solid #dce8e1;
        border-radius: 10px;
    }

    /* Captions */
    [data-testid="stMain"] [data-testid="stCaptionContainer"] {
        color: #52675d !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- INITIALIZATION ----------------

initialize_database()

if "document_text" not in st.session_state:
    st.session_state.document_text = ""

if "document_name" not in st.session_state:
    st.session_state.document_name = ""

if "summary" not in st.session_state:
    st.session_state.summary = ""

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("# 📚 PaperPilot AI")
    st.caption("Your intelligent document companion")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard",
            "📄 Document Analysis",
            "💬 Ask Your Document",
            "📚 Document History",
            "ℹ️ About",
        ],
    )

    st.divider()
    st.caption("Powered by Google Gemini")

# ---------------- DASHBOARD ----------------

if page == "🏠 Dashboard":
    documents = get_documents()
    total_docs = len(documents)
    total_words = sum(row[3] or 0 for row in documents)

    st.markdown(
        """
        <div class="hero">
            <h1>Welcome to PaperPilot AI ✨</h1>
            <p>Understand documents faster. Discover insights. Ask smarter questions.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("### Your workspace")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            f'<div class="metric-card"><h2>{total_docs}</h2>'
            '<p>Documents analyzed</p></div>',
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            f'<div class="metric-card"><h2>{total_words:,}</h2>'
            '<p>Words processed</p></div>',
            unsafe_allow_html=True,
        )

    with c3:
        st.markdown(
            f'<div class="metric-card"><h2>{total_docs}</h2>'
            '<p>Saved summaries</p></div>',
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="section-title">What can PaperPilot do?</div>',
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)

    with c1:
        st.info(
            "📄 **Smart document analysis**\n\n"
            "Upload PDF files and generate structured AI summaries."
        )
        st.info(
            "💬 **Document Q&A**\n\n"
            "Ask questions and receive answers based on your uploaded document."
        )

    with c2:
        st.info(
            "🎯 **Key point extraction**\n\n"
            "Discover important findings and concepts from lengthy documents."
        )
        st.info(
            "📚 **Document history**\n\n"
            "Access previously analyzed documents and their summaries."
        )

# ---------------- DOCUMENT ANALYSIS ----------------

elif page == "📄 Document Analysis":
    st.title("📄 Document Analysis")
    st.caption("Upload a PDF document to begin.")

    uploaded_file = st.file_uploader(
        "Choose your PDF document",
        type=["pdf"],
    )

    if uploaded_file:
        st.success(f"Selected: {uploaded_file.name}")

        if st.button("🚀 Analyze Document", use_container_width=True):
            try:
                with st.spinner("Extracting document text..."):
                    text = extract_text(uploaded_file)

                st.session_state.document_text = text
                st.session_state.document_name = uploaded_file.name
                stats = get_document_stats(text)

                st.success("Document extracted successfully!")

                col1, col2, col3 = st.columns(3)
                col1.metric("Words", f"{stats['words']:,}")
                col2.metric("Sentences", f"{stats['sentences']:,}")
                col3.metric("Characters", f"{stats['characters']:,}")

                with st.spinner("Generating AI summary..."):
                    summary = summarize_document(text)

                st.session_state.summary = summary

                save_document(
                    uploaded_file.name,
                    summary,
                    stats["words"],
                )

                st.success("AI analysis completed!")

            except Exception as error:
                st.error(f"Analysis failed: {error}")

    if st.session_state.summary:
        st.divider()
        st.subheader("✨ AI Document Summary")
        st.markdown(st.session_state.summary)

        st.download_button(
            "⬇️ Download Summary",
            data=st.session_state.summary,
            file_name="PaperPilot_AI_Summary.txt",
            mime="text/plain",
        )

        if st.button("🎯 Extract Key Points"):
            try:
                with st.spinner("Extracting important points..."):
                    points = extract_key_points(st.session_state.document_text)
                st.markdown("### Important Key Points")
                st.markdown(points)
            except Exception as error:
                st.error(f"Could not extract key points: {error}")

# ---------------- DOCUMENT Q&A ----------------

elif page == "💬 Ask Your Document":
    st.title("💬 Ask Your Document")
    st.caption("Have a conversation with your uploaded document.")

    if not st.session_state.document_text:
        st.warning("Please analyze a document first in Document Analysis.")
    else:
        question = st.text_area(
            "Enter your question",
            placeholder="What are the main findings of this document?",
        )

        if st.button("Ask PaperPilot AI", use_container_width=True):
            if not question.strip():
                st.warning("Please enter a question.")
            else:
                try:
                    with st.spinner("Finding your answer..."):
                        answer = answer_question(
                            st.session_state.document_text,
                            question,
                        )

                    st.markdown("### ✨ Answer")
                    st.markdown(answer)

                except Exception as error:
                    st.error(f"Could not generate answer: {error}")

# ---------------- DOCUMENT HISTORY ----------------

elif page == "📚 Document History":
    st.title("📚 Document History")
    st.caption("Your previously analyzed documents.")

    documents = get_documents()

    if not documents:
        st.info("No documents have been analyzed yet.")
    else:
        for row in documents:
            doc_id, filename, summary, words, created_at = row

            with st.expander(f"📄 {filename} — {created_at}"):
                st.write(f"**Words:** {words:,}")
                st.markdown(summary or "No summary available.")

                st.download_button(
                    "Download summary",
                    data=summary or "",
                    file_name=f"Summary_{doc_id}.txt",
                    key=f"download_{doc_id}",
                )

                if st.button("Delete record", key=f"delete_{doc_id}"):
                    delete_document(doc_id)
                    st.rerun()

# ---------------- ABOUT ----------------

elif page == "ℹ️ About":
    st.title("ℹ️ About PaperPilot AI")

    st.markdown(
        """
        **PaperPilot AI** is an AI-powered document understanding
        application designed to simplify the way people read and
        interact with documents.

        ### Technology Stack

        - Python
        - Streamlit
        - Google Gemini API
        - PyPDF
        - SQLite

        ### Main Capabilities

        - PDF text extraction
        - AI-generated document summaries
        - Question answering
        - Key point extraction
        - Document history

        ### Privacy

        Documents are processed by the application and text is sent
        to the configured Gemini API for AI analysis. Do not upload
        confidential documents unless you are comfortable with that
        processing.
        """
    )

    st.caption("PaperPilot AI | Built with Python and Generative AI")
