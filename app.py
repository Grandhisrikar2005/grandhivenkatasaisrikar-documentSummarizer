import streamlit as st

from text_extractor import extract_text
from summarizer import summarize_text


st.set_page_config(
    page_title="Document Summarizer",
    page_icon="📄",
    layout="centered"
)


st.title("📄 Document Summarizer")

st.write(
    "Upload a PDF, DOCX, or TXT document "
    "and generate an AI-powered summary."
)


uploaded_file = st.file_uploader(
    "Upload your document",
    type=["pdf", "docx", "txt"]
)


if uploaded_file:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("✨ Generate Summary"):

        try:

            with st.spinner("Extracting text..."):

                text = extract_text(uploaded_file)

            if not text.strip():

                st.error(
                    "The uploaded document does not contain readable text."
                )

            else:

                st.subheader("📖 Document Preview")

                st.text_area(
                    "Extracted text",
                    text[:5000],
                    height=250
                )

                with st.spinner(
                    "Generating summary... "
                    "This may take some time the first time."
                ):

                    summary = summarize_text(text)

                st.subheader("📝 Generated Summary")

                st.write(summary)

                st.download_button(
                    label="⬇️ Download Summary",
                    data=summary,
                    file_name="summary.txt",
                    mime="text/plain"
                )

        except Exception as e:

            st.error(
                f"An error occurred: {str(e)}"
            )