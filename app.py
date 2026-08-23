import streamlit as st


from text_extractor import extract_text
from summarizer import summarize_text


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="DocSum | Document Summarizer",
    page_icon="D",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    /* =====================================================
       GLOBAL
       ===================================================== */

    .stApp {
        background: #f5f7fb;
        color: #172033;
    }

    .block-container {
        max-width: 1180px;
        padding-top: 0.8rem;
        padding-bottom: 4rem;
    }

    /* Remove excessive Streamlit spacing */
    div[data-testid="stVerticalBlock"] {
        gap: 0.6rem;
    }


    /* =====================================================
       NAVIGATION
       ===================================================== */

    .docsum-navbar {
        height: 60px;

        display: flex;
        align-items: center;
        justify-content: space-between;

        border-bottom: 1px solid #e2e7ef;

        margin-bottom: 48px;
    }

    .docsum-brand {
        display: flex;
        align-items: center;
        gap: 10px;

        color: #172033;

        font-size: 17px;
        font-weight: 750;
    }

    .docsum-logo {
        width: 32px;
        height: 32px;

        display: flex;
        align-items: center;
        justify-content: center;

        border-radius: 8px;

        background: #315dcc;
        color: #ffffff;

        font-size: 14px;
        font-weight: 800;
    }

    .docsum-nav-text {
        color: #7c8798;
        font-size: 13px;
    }


    /* =====================================================
       HERO
       ===================================================== */

    .docsum-eyebrow {
        display: inline-block;

        padding: 5px 11px;

        border-radius: 20px;

        background: #edf2ff;
        border: 1px solid #d7e1ff;

        color: #315dcc;

        font-size: 10px;
        font-weight: 800;

        letter-spacing: 0.8px;

        margin-bottom: 12px;
    }

    .docsum-title {
        color: #172033;

        font-size: 42px;
        line-height: 1.12;

        font-weight: 760;

        letter-spacing: -1.3px;

        margin-bottom: 10px;
    }

    .docsum-subtitle {
        max-width: 700px;

        color: #697588;

        font-size: 16px;
        line-height: 1.65;

        margin-bottom: 30px;
    }


    /* =====================================================
       UPLOAD INFORMATION CARD
       ===================================================== */

    .upload-info-card {
        background: #ffffff;

        border: 1px solid #dce2eb;

        border-radius: 14px;

        padding: 23px 25px;

        box-shadow:
            0 3px 14px rgba(20, 35, 60, 0.035);
    }

    .upload-info-title {
        color: #172033;

        font-size: 18px;

        font-weight: 720;

        margin-bottom: 4px;
    }

    .upload-info-text {
        color: #7a8494;

        font-size: 13px;
    }


    /* =====================================================
       FILE UPLOADER
       ===================================================== */

    [data-testid="stFileUploader"] {
        background: #ffffff;

        border: 1px dashed #b7c0cf;

        border-radius: 12px;

        padding: 8px;

        margin-top: 2px;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: #315dcc;

        background: #fafcff;
    }


    /* =====================================================
       OPTION CARD
       ===================================================== */

    .options-title {
        color: #273348;

        font-size: 15px;

        font-weight: 700;

        margin-top: 15px;

        margin-bottom: 2px;
    }

    .options-description {
        color: #7a8494;

        font-size: 12px;

        margin-bottom: 8px;
    }


    /* =====================================================
       RADIO BUTTON
       ===================================================== */

    div[role="radiogroup"] {
        gap: 10px;
    }


    /* =====================================================
       PROCESS STEPS
       ===================================================== */

    .process-label {
        color: #7c8798;

        font-size: 11px;

        font-weight: 800;

        letter-spacing: 0.8px;

        margin-top: 25px;

        margin-bottom: 8px;
    }

    .process-box {
        background: #ffffff;

        border: 1px solid #dfe5ed;

        border-radius: 10px;

        padding: 15px 17px;

        min-height: 72px;
    }

    .process-number {
        color: #315dcc;

        font-size: 10px;

        font-weight: 800;

        margin-bottom: 4px;
    }

    .process-name {
        color: #263246;

        font-size: 13px;

        font-weight: 650;
    }

    .process-arrow {
        display: flex;

        height: 72px;

        align-items: center;

        justify-content: center;

        color: #a3adbb;

        font-size: 18px;
    }


    /* =====================================================
       FILE INFORMATION
       ===================================================== */

    .file-info-card {
        background: #ffffff;

        border: 1px solid #dce2eb;

        border-radius: 12px;

        padding: 16px 19px;

        margin-top: 18px;

        display: flex;

        align-items: center;

        justify-content: space-between;
    }

    .file-name {
        color: #202b3c;

        font-size: 14px;

        font-weight: 700;
    }

    .file-meta {
        color: #7d8797;

        font-size: 12px;

        margin-top: 3px;
    }

    .file-extension {
        background: #eef2f8;

        color: #536075;

        border-radius: 6px;

        padding: 6px 10px;

        font-size: 10px;

        font-weight: 800;
    }


    /* =====================================================
       MAIN BUTTON
       ===================================================== */

    .stButton > button {
        width: 100%;

        height: 45px;

        margin-top: 7px;

        border-radius: 9px;

        border: 1px solid #315dcc;

        background: #315dcc;

        color: #ffffff;

        font-size: 14px;

        font-weight: 700;

        transition: 0.15s ease;
    }

    .stButton > button:hover {
        background: #284fae;

        border-color: #284fae;

        color: #ffffff;
    }


    /* =====================================================
       SECTION HEADINGS
       ===================================================== */

    .section-heading {
        color: #172033;

        font-size: 21px;

        font-weight: 730;

        margin-top: 36px;

        margin-bottom: 13px;
    }


    /* =====================================================
       STATISTICS
       ===================================================== */

    .stat-card {
        background: #ffffff;

        border: 1px solid #dce2eb;

        border-radius: 11px;

        padding: 18px 20px;

        min-height: 88px;
    }

    .stat-value {
        color: #172033;

        font-size: 25px;

        font-weight: 760;
    }

    .stat-label {
        color: #7b8696;

        font-size: 12px;

        margin-top: 3px;
    }


    /* =====================================================
       RESULT HEADER
       ===================================================== */

    .result-header {
        background: #fbfcfe;

        border: 1px solid #dce2eb;

        border-bottom: none;

        border-radius: 11px 11px 0 0;

        padding: 13px 16px;

        color: #263246;

        font-size: 13px;

        font-weight: 700;
    }


    /* =====================================================
       SUMMARY BOX
       ===================================================== */

    .summary-box {
        background: #ffffff;

        border: 1px solid #dce2eb;

        border-radius: 0 0 11px 11px;

        padding: 20px;

        min-height: 335px;

        color: #354154;

        font-size: 14px;

        line-height: 1.85;

        box-sizing: border-box;
    }


    /* =====================================================
       ORIGINAL TEXT
       ===================================================== */

    textarea {
        background: #ffffff !important;

        color: #4c596c !important;

        border: 1px solid #dce2eb !important;

        border-radius: 0 0 11px 11px !important;

        font-size: 13px !important;

        line-height: 1.65 !important;
    }


    /* =====================================================
       DOWNLOAD
       ===================================================== */

    .stDownloadButton > button {
        width: 100%;

        height: 43px;

        border-radius: 9px;

        background: #ffffff;

        border: 1px solid #cbd5e5;

        color: #315dcc;

        font-size: 13px;

        font-weight: 700;
    }

    .stDownloadButton > button:hover {
        background: #f2f5ff;

        border-color: #315dcc;

        color: #284fae;
    }


    /* =====================================================
       FOOTER
       ===================================================== */

    .docsum-footer {
        border-top: 1px solid #e3e7ed;

        margin-top: 55px;

        padding-top: 20px;

        text-align: center;

        color: #98a1af;

        font-size: 11px;
    }


    /* =====================================================
       MOBILE
       ===================================================== */

    @media (max-width: 750px) {

        .docsum-title {
            font-size: 32px;
        }

        .docsum-nav-text {
            display: none;
        }

    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# NAVIGATION
# =========================================================

st.html(
    """
    <div class="docsum-navbar">

        <div class="docsum-brand">

            <div class="docsum-logo">
                D
            </div>

            DocSum

        </div>

        <div class="docsum-nav-text">
            Document analysis workspace
        </div>

    </div>
    """
)


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## DocSum")

    st.caption(
        "Document Summarization Workspace"
    )

    st.divider()

    st.markdown("### Supported formats")

    st.write("PDF")
    st.write("DOCX")
    st.write("TXT")

    st.divider()

    st.markdown("### Model")

    st.write("BART Large CNN")

    st.caption(
        "Transformer-based abstractive summarization."
    )

    st.divider()

    st.caption(
        "Built with Python, Streamlit and "
        "Hugging Face Transformers."
    )


# =========================================================
# HERO
# =========================================================

st.html(
    """
    <div>

        <div class="docsum-eyebrow">
            DOCUMENT ANALYSIS
        </div>

        <div class="docsum-title">
            Document Summarizer
        </div>

        <div class="docsum-subtitle">
            Turn lengthy documents into clear, readable summaries.
            Upload a file and let the summarization model identify
            and condense the most important information.
        </div>

    </div>
    """
)


# =========================================================
# UPLOAD INFORMATION
# =========================================================

st.html(
    """
    <div class="upload-info-card">

        <div class="upload-info-title">
            Upload a document
        </div>

        <div class="upload-info-text">
            Choose a PDF, DOCX or TXT file to begin.
        </div>

    </div>
    """
)


# =========================================================
# FILE UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "Choose document",
    type=["pdf", "docx", "txt"],
    label_visibility="collapsed"
)


# =========================================================
# SUMMARY OPTIONS
# =========================================================

st.html(
    """
    <div class="options-title">
        Summary length
    </div>

    <div class="options-description">
        Choose a preset or specify your own target word count.
    </div>
    """
)


summary_mode = st.radio(
    "Summary mode",
    ["Preset", "Custom"],
    horizontal=True,
    label_visibility="collapsed"
)


# =========================================================
# PRESET MODE
# =========================================================

if summary_mode == "Preset":

    summary_length = st.select_slider(
        "Summary size",
        options=[
            "Short",
            "Medium",
            "Long"
        ],
        value="Medium"
    )

    preset_limits = {
        "Short": 80,
        "Medium": 160,
        "Long": 280
    }

    target_words = preset_limits[
        summary_length
    ]

    descriptions = {
        "Short":
            "Brief overview containing only the main points.",

        "Medium":
            "Balanced summary covering the important information.",

        "Long":
            "Detailed summary retaining more context."
    }

    st.caption(
        descriptions[summary_length]
        + f" Target: approximately {target_words} words."
    )


# =========================================================
# CUSTOM MODE
# =========================================================

else:

    target_words = st.number_input(
        "Target word limit",
        min_value=40,
        max_value=1000,
        value=200,
        step=10
    )

    summary_length = "Custom"

    st.caption(
        f"The summary will target approximately "
        f"{target_words} words."
    )


# =========================================================
# PROCESS WORKFLOW
# =========================================================

st.html(
    """
    <div class="process-label">
        PROCESS
    </div>
    """
)


process_col1, arrow1, process_col2, arrow2, process_col3 = st.columns(
    [1, 0.08, 1, 0.08, 1]
)


with process_col1:

    st.html(
        """
        <div class="process-box">

            <div class="process-number">
                01
            </div>

            <div class="process-name">
                Upload
            </div>

        </div>
        """
    )


with arrow1:

    st.html(
        """
        <div class="process-arrow">
            →
        </div>
        """
    )


with process_col2:

    st.html(
        """
        <div class="process-box">

            <div class="process-number">
                02
            </div>

            <div class="process-name">
                Extract text
            </div>

        </div>
        """
    )


with arrow2:

    st.html(
        """
        <div class="process-arrow">
            →
        </div>
        """
    )


with process_col3:

    st.html(
        """
        <div class="process-box">

            <div class="process-number">
                03
            </div>

            <div class="process-name">
                Generate summary
            </div>

        </div>
        """
    )


# =========================================================
# FILE PROCESSING
# =========================================================

if uploaded_file:

    extension = (
        uploaded_file.name
        .split(".")[-1]
        .upper()
    )

    size_kb = uploaded_file.size / 1024


    # -----------------------------------------------------
    # FILE INFORMATION
    # -----------------------------------------------------

    st.html(
        f"""
        <div class="file-info-card">

            <div>

                <div class="file-name">
                    {uploaded_file.name}
                </div>

                <div class="file-meta">
                    {size_kb:.1f} KB · Ready to process
                </div>

            </div>

            <div class="file-extension">
                {extension}
            </div>

        </div>
        """
    )


    # -----------------------------------------------------
    # GENERATE BUTTON
    # -----------------------------------------------------

    if st.button(
        "Generate Summary",
        key="generate_summary"
    ):

        # =================================================
        # STEP 1 — EXTRACT TEXT
        # =================================================

        with st.spinner(
            "Reading document..."
        ):

            try:

                text = extract_text(
                    uploaded_file
                )

            except Exception as e:

                st.error(
                    f"Unable to read the document: {e}"
                )

                st.stop()


        # -------------------------------------------------
        # EMPTY DOCUMENT CHECK
        # -------------------------------------------------

        if not text.strip():

            st.error(
                "No readable text was found "
                "in the uploaded document."
            )

            st.stop()


        original_words = len(
            text.split()
        )


        # =================================================
        # STEP 2 — GENERATE SUMMARY
        # =================================================

        with st.spinner(
            "Generating summary with BART..."
        ):

            try:

                summary = summarize_text(
                    text,
                    length=summary_length,
                    target_words=target_words
                )

            except Exception as e:

                st.error(
                    f"Unable to generate the summary: {e}"
                )

                st.stop()


        # =================================================
        # SUMMARY STATISTICS
        # =================================================

        summary_words = len(
            summary.split()
        )


        if original_words > 0:

            reduction = (
                (
                    original_words
                    - summary_words
                )
                / original_words
            ) * 100

        else:

            reduction = 0


        # =================================================
        # DOCUMENT OVERVIEW
        # =================================================

        st.html(
            """
            <div class="section-heading">
                Document overview
            </div>
            """
        )


        stat1, stat2, stat3 = st.columns(3)


        with stat1:

            st.html(
                f"""
                <div class="stat-card">

                    <div class="stat-value">
                        {original_words:,}
                    </div>

                    <div class="stat-label">
                        Original words
                    </div>

                </div>
                """
            )


        with stat2:

            st.html(
                f"""
                <div class="stat-card">

                    <div class="stat-value">
                        {summary_words:,}
                    </div>

                    <div class="stat-label">
                        Summary words
                    </div>

                </div>
                """
            )


        with stat3:

            st.html(
                f"""
                <div class="stat-card">

                    <div class="stat-value">
                        {reduction:.1f}%
                    </div>

                    <div class="stat-label">
                        Content reduction
                    </div>

                </div>
                """
            )


        # =================================================
        # RESULTS
        # =================================================

        st.html(
            """
            <div class="section-heading">
                Results
            </div>
            """
        )


        left, right = st.columns(
            2,
            gap="large"
        )


        # =================================================
        # ORIGINAL DOCUMENT
        # =================================================

        with left:

            st.html(
                """
                <div class="result-header">
                    Original document
                </div>
                """
            )

            st.text_area(
                "Extracted document text",
                text[:10000],
                height=335,
                label_visibility="collapsed"
            )


        # =================================================
        # GENERATED SUMMARY
        # =================================================

        with right:

            st.html(
                f"""
                <div class="result-header">
                    Generated summary · {summary_length}
                </div>

                <div class="summary-box">
                    {summary}
                </div>
                """
            )


        # =================================================
        # EXPORT
        # =================================================

        st.html(
            """
            <div class="section-heading">
                Export
            </div>
            """
        )


        download_col, empty_col = st.columns(
            [1, 2]
        )


        with download_col:

            st.download_button(
                label="Download summary",
                data=summary,
                file_name="document_summary.txt",
                mime="text/plain"
            )


# =========================================================
# FOOTER
# =========================================================

st.html(
    """
    <div class="docsum-footer">
        DocSum · Document Summarization System ·
        Python + Streamlit + BART
    </div>
    """
)