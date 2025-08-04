import pdfplumber
import pytesseract
from PIL import Image
from docx import Document

def extract_pdf(pdf_path):
    try:
        with pdfplumber.open(pdf_path) as pdf:
            ocr_text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    ocr_text += page_text + "\n"
        return ocr_text
    except Exception as e:
        return f"Error during OCR: {e}"
    
def extract_image(image_path):
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img)
        return text.strip()
    except Exception as e:
        return f"Error during OCR: {e}"
    
def extract_docx(docx_path):
    try:
        doc = Document(docx_path)
        full_text = [para.text for para in doc.paragraphs if para.text.strip()]
        return "\n".join(full_text).strip()
    except Exception as e:
        return f"Error reading DOCX file: {e}"