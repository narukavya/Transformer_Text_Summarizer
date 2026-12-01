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

# Generate Button
if st.button("Generate Summary"):

    if text.strip():

        with st.spinner("Generating Summary..."):
            summary = summarize_text(text, length)

        st.subheader("Summary")
        st.success(summary)

    else:
        st.warning("Please enter some text.")