
from pypdf import PdfReader
from docx import Document
from io import BytesIO


def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    # Extract text from PDF
    if file_name.endswith(".pdf"):

        pdf_reader = PdfReader(BytesIO(uploaded_file.getvalue()))

        extracted_text = ""

        for page in pdf_reader.pages:
            page_text = page.extract_text()

            if page_text:
                extracted_text += page_text + "\n"

        return extracted_text.strip()

    # Extract text from DOCX
    elif file_name.endswith(".docx"):

        document = Document(BytesIO(uploaded_file.getvalue()))

        extracted_text = ""

        for paragraph in document.paragraphs:
            if paragraph.text.strip():
                extracted_text += paragraph.text + "\n"

        return extracted_text.strip()

    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")


if __name__ == "__main__":
    print("Resume Parser module loaded successfully!")