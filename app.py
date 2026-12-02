import streamlit as st
from summarizer import summarize_text

st.set_page_config(
    page_title="Transformer Text Summarizer",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Transformer Text Summarizer")

st.write(
    "Paste any text and generate a summary using the Gemini Transformer model."
)

# Summary Length Selector
length = st.selectbox(
    "Select Summary Length",
    ["Short", "Medium", "Long"]
)

# Text Input
text = st.text_area(
    "Enter Text",
    height=250,
    placeholder="Paste your text here..."
)


if text:

    word_count = len(text.split())
    char_count = len(text)

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Words", word_count)

    with col2:
        st.metric("Characters", char_count)

# Generate Button
if st.button("Generate Summary"):

    if text.strip():

        with st.spinner("Generating Summary..."):
            summary = summarize_text(text, length)

            st.subheader("Summary")
            st.success(summary)
            st.download_button(
                label="📥 Download Summary",
                data=summary,
                file_name="summary.txt",
                mime="text/plain"
            )

            summary_words = len(summary.split())

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Input Words", word_count)

            with col2:
                st.metric("Summary Words", summary_words)

    else:
        st.warning("Please enter some text.")