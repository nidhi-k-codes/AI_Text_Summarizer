import streamlit as st
from summarize import summarize_text 
from dotenv import load_dotenv
import os
load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")



st.set_page_config(
    page_title="AI Text Summarizer",
    page_icon="📝",
    layout="wide"
)

st.title("AI Text Summarizer")

st.sidebar.title("Settings")

language = st.sidebar.selectbox(
    "Choose Summary Language",
    ["English", "Hindi"]
)

length = st.sidebar.selectbox(
    "Choose Summary Length",
    ["Short", "Medium", "Long"]
)

st.header("Enter Your Text")

# Manual text input
text = st.text_area(
    "Paste your paragraph here:",
    height=200
)

# File uploader
uploaded_file = st.file_uploader(
    "Or upload a text file",
    type=["txt"]
)

uploaded_text = ""
file_is_valid = True

# Read uploaded file
if uploaded_file is not None:

    try:
        uploaded_text = uploaded_file.getvalue().decode("utf-8")

        st.success("File uploaded successfully!")

        st.subheader("Uploaded File Content")
        st.write(uploaded_text)

    except UnicodeDecodeError:
        st.error("Please upload a valid UTF-8 text file.")
        file_is_valid = False

# Generate button
if st.button("Generate Summary"):

    if not file_is_valid:
        st.warning("Please upload a valid text file.")

    else:
        final_text = uploaded_text if uploaded_file is not None else text

        if final_text.strip():

            st.success("Your text has been received!")

            st.subheader("Your Original Text")
            st.write(final_text)

            summary=summarize_text(final_text)
            st.subheader("your summary")
            st.success("Summary generated successfully!")
            st.write(summary)
        else:
            st.warning("Please enter or upload some text.")