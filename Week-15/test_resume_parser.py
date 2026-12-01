
import unittest
from pathlib import Path

from resume_parser import extract_resume_text


class LocalFile:

    def __init__(self, path):
        self.name = path.name
        self._data = path.read_bytes()

    def getvalue(self):
        return self._data


class TestResumeParser(unittest.TestCase):

    def setUp(self):
        self.project_dir = Path(__file__).resolve().parent

    def test_pdf_extraction(self):

        file_path = self.project_dir / "sample_resume.pdf"
        uploaded_file = LocalFile(file_path)

        extracted_text = extract_resume_text(uploaded_file)

        self.assertTrue(extracted_text)
        self.assertIn("Rahul Sharma", extracted_text)

    def test_docx_extraction(self):

        file_path = self.project_dir / "sample_resume.docx"
        uploaded_file = LocalFile(file_path)

        extracted_text = extract_resume_text(uploaded_file)

        self.assertTrue(extracted_text)
        self.assertIn("Rahul Sharma", extracted_text)

    def test_unsupported_file_format(self):

        class UnsupportedFile:
            name = "resume.txt"

        with self.assertRaises(ValueError):
            extract_resume_text(UnsupportedFile())


if __name__ == "__main__":
    unittest.main()
