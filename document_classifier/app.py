import streamlit as st
from utils.file_handler import save_uploaded_file
from pathlib import Path
from utils.text_extract import extract_docx,extract_image,extract_pdf
from utils.ai import file_classification
st.set_page_config(page_title="Document Classifier Demo", layout="centered")

st.title("📄 AI Document Classifier")

uploaded_file = st.file_uploader("Upload a file", type=["pdf", "docx", "png", "jpg", "jpeg"])

if uploaded_file is not None:
    file_path = save_uploaded_file(uploaded_file)
    st.success(f"File uploaded and saved to: {file_path}")
    
    extension = Path(file_path).suffix[1:].lower()  
    if st.button("Classify Document"):
        
        text = ""

        if extension == "pdf":
            text = extract_pdf(file_path)
        elif extension == "docx":
            text = extract_docx(file_path)
        elif extension in ["png", "jpg", "jpeg"]:
            text = extract_image(file_path)
        else:
            st.error('❌ File type not supported. Accepted: ["pdf", "docx", "png", "jpg", "jpeg"]')

        if text:
            result = file_classification(text)
            st.success("📑 Document Type: " + result)
            #st.text_area("📝 Extracted Text", value=text, height=300)
        else:
            st.warning("⚠️ No text could be extracted from the document.")
    try:
        Path(file_path).unlink()
    except Exception as e:
        st.warning(f"Failed to delete the temporary file: {e}")