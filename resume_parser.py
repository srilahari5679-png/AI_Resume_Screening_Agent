import PyPDF2
from docx import Document

# Function to extract text from PDF
def extract_text_from_pdf(file):
    text = ""

    pdf_reader = PyPDF2.PdfReader(file)

    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"

    return text


# Function to extract text from DOCX
def extract_text_from_docx(file):
    text = ""

    doc = Document(file)

    for para in doc.paragraphs:
        text += para.text + "\n"

    return text