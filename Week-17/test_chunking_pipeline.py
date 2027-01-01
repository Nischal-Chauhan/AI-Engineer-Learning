"""Unit tests for Week 17 Document Chunking Pipeline."""

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from chunking_pipeline import (
    _extract_word_boundary_overlap,
    build_chunks,
    clean_text,
    export_chunks_json,
    fixed_size_chunk,
    load_document,
    recursive_chunk,
    validate_chunking_params,
)


WEEK_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = WEEK_DIR.parent
SAMPLE_PDF = PROJECT_ROOT / "Week-15" / "sample_resume.pdf"
SAMPLE_DOCX = PROJECT_ROOT / "Week-15" / "sample_resume.docx"

HAS_PYPDF = importlib.util.find_spec("pypdf") is not None
HAS_DOCX = importlib.util.find_spec("python_docx") is not None or importlib.util.find_spec("docx") is not None


class TestChunkingPipeline(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.tmp_path = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def _write_temp_file(self, filename: str, content: str) -> Path:
        file_path = self.tmp_path / filename
        file_path.write_text(content, encoding="utf-8")
        return file_path

    # --- Cleaning & Extraction ---

    def test_clean_text_preserves_casing_and_punctuation(self):
        raw = "  Hello,   World!  \r\n\r\n\r\n  RAG keeps  punctuation:  100%.  "
        cleaned = clean_text(raw)
        self.assertEqual(cleaned, "Hello, World!\n\nRAG keeps punctuation: 100%.")

    def test_txt_extraction(self):
        txt_path = self._write_temp_file("notes.txt", "First line.\n\nSecond   line.")
        segments = load_document(txt_path)

        self.assertEqual(len(segments), 1)
        self.assertIsNone(segments[0]["page_number"])
        self.assertEqual(segments[0]["text"], "First line.\n\nSecond line.")

    @unittest.skipUnless(HAS_PYPDF, "pypdf is not installed in this environment")
    def test_pdf_extraction_preserves_page_number(self):
        segments = load_document(SAMPLE_PDF)

        self.assertGreaterEqual(len(segments), 1)
        self.assertEqual(segments[0]["page_number"], 1)
        self.assertIn("Rahul Sharma", segments[0]["text"])

    @unittest.skipUnless(HAS_DOCX, "python-docx is not installed in this environment")
    def test_docx_extraction_preserves_paragraphs(self):
        segments = load_document(SAMPLE_DOCX)

        self.assertEqual(len(segments), 1)
        self.assertIsNone(segments[0]["page_number"])
        self.assertIn("Rahul Sharma", segments[0]["text"])
        self.assertIn("\n\n", segments[0]["text"])

    # --- Chunking Strategies & Overlap ---

    def test_fixed_size_chunking_respects_size_and_overlap(self):
        text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        chunks = fixed_size_chunk(text, chunk_size=10, chunk_overlap=3)

        self.assertEqual(chunks, ["ABCDEFGHIJ", "HIJKLMNOPQ", "OPQRSTUVWX", "VWXYZ"])
        for chunk in chunks:
            self.assertLessEqual(len(chunk), 10)
        # Adjacent chunks share the trailing 3 chars of the previous chunk.
        self.assertEqual(chunks[0][-3:], chunks[1][:3])
        self.assertEqual(chunks[1][-3:], chunks[2][:3])

    def test_recursive_chunking_prefers_natural_boundaries(self):
        text = (
            "Paragraph one explains why RAG exists. It keeps answers grounded.\n\n"
            "Paragraph two explains chunking. Overlap keeps context across cuts.\n\n"
            "Paragraph three explains metadata. Metadata tracks file and page."
        )
        chunks = recursive_chunk(text, chunk_size=90, chunk_overlap=15)

        self.assertGreater(len(chunks), 1)
        for chunk in chunks:
            self.assertLessEqual(len(chunk), 90)
        self.assertTrue(any("Paragraph one" in chunk for chunk in chunks))
        self.assertTrue(any("Paragraph three" in chunk for chunk in chunks))

    # --- Word-Boundary Overlap ---

    def test_word_boundary_overlap_snaps_forward_mid_word(self):
        text = "external documents instead of relying only on memorized training data."
        # 50 chars from the end lands inside "instead" ("nstead of relying...").
        overlap = _extract_word_boundary_overlap(text, max_overlap=50)
        self.assertEqual(overlap, "of relying only on memorized training data.")
        self.assertLessEqual(len(overlap), 50)

    def test_word_boundary_overlap_keeps_complete_word_at_boundary(self):
        text = "RAG keeps answers accurate."
        # "answers accurate." is 17 chars, preceded by a space.
        overlap = _extract_word_boundary_overlap(text, max_overlap=17)
        self.assertEqual(overlap, "answers accurate.")

    def test_word_boundary_overlap_long_unbroken_word_fallback(self):
        long_token = "https://example.com/" + ("a" * 60)
        overlap = _extract_word_boundary_overlap(long_token, max_overlap=25)
        self.assertEqual(overlap, long_token[-25:])
        self.assertEqual(len(overlap), 25)

    def test_word_boundary_overlap_whitespace_only_returns_empty(self):
        text = "Some sentence" + (" " * 20)
        overlap = _extract_word_boundary_overlap(text, max_overlap=15)
        self.assertEqual(overlap, "")

    def test_recursive_sample_doc_respects_size_and_word_boundaries(self):
        sample_txt = WEEK_DIR / "sample_docs" / "sample_rag_notes.txt"
        chunks = build_chunks(
            sample_txt,
            strategy="recursive",
            chunk_size=280,
            chunk_overlap=50,
        )
        self.assertGreater(len(chunks), 1)
        for index, chunk in enumerate(chunks):
            self.assertLessEqual(len(chunk["text"]), 280)
            self.assertEqual(chunk["metadata"]["char_count"], len(chunk["text"]))
            self.assertTrue(chunk["text"].strip())
            if index > 0:
                first_word = chunk["text"].split()[0]
                # Every overlapping chunk starts with a full word from the previous chunk.
                self.assertIn(f" {first_word}", f" {chunks[index - 1]['text']}")

    # --- Metadata ---

    def test_metadata_correctness_on_txt(self):
        content = " ".join(f"Sentence number {i} explains RAG chunking." for i in range(1, 15))
        txt_path = self._write_temp_file("guide.txt", content)

        chunks = build_chunks(txt_path, strategy="recursive", chunk_size=120, chunk_overlap=20)
        self.assertGreater(len(chunks), 1)

        total = len(chunks)
        for index, chunk in enumerate(chunks):
            meta = chunk["metadata"]
            self.assertEqual(chunk["chunk_id"], f"guide_c{index}")
            self.assertEqual(meta["source"], "guide.txt")
            self.assertEqual(meta["file_type"], ".txt")
            self.assertIsNone(meta["page_number"])
            self.assertEqual(meta["strategy"], "recursive")
            self.assertEqual(meta["chunk_index"], index)
            self.assertEqual(meta["total_chunks"], total)
            self.assertEqual(meta["char_count"], len(chunk["text"]))
            self.assertLessEqual(meta["char_count"], 120)

    # --- Validation & Error Handling ---

    def test_invalid_parameters_raise_value_error(self):
        invalid_cases = [
            (0, 0, "fixed"),
            (-10, 0, "fixed"),
            (50, -1, "fixed"),
            (50, 50, "fixed"),
            (50, 60, "recursive"),
            (50, 10, "unknown_strategy"),
            (True, 0, "fixed"),
            (50, False, "fixed"),
        ]
        for size, overlap, strategy in invalid_cases:
            with self.subTest(size=size, overlap=overlap, strategy=strategy):
                with self.assertRaises(ValueError):
                    validate_chunking_params(size, overlap, strategy=strategy)

    def test_empty_document_raises_value_error(self):
        empty_path = self._write_temp_file("empty.txt", "   \n\t\n  ")
        with self.assertRaises(ValueError):
            build_chunks(empty_path)

    def test_missing_file_raises_file_not_found(self):
        missing = self.tmp_path / "does_not_exist.txt"
        with self.assertRaises(FileNotFoundError):
            load_document(missing)

    def test_unsupported_extension_raises_value_error(self):
        csv_path = self._write_temp_file("data.csv", "a,b\n1,2\n")
        with self.assertRaises(ValueError):
            load_document(csv_path)

    @unittest.skipUnless(HAS_PYPDF, "pypdf is not installed in this environment")
    def test_corrupt_pdf_raises_value_error(self):
        corrupt_pdf = self.tmp_path / "corrupt.pdf"
        corrupt_pdf.write_bytes(b"not a real pdf binary stream")
        with self.assertRaises(ValueError):
            load_document(corrupt_pdf)

    # --- JSON Export & Reload ---

    def test_json_export_and_reload(self):
        txt_path = self._write_temp_file(
            "export_test.txt",
            "RAG uses clean chunks. Metadata keeps track of where each chunk came from.",
        )
        chunks = build_chunks(txt_path, strategy="fixed", chunk_size=40, chunk_overlap=10)
        output_file = self.tmp_path / "nested" / "chunks.json"

        saved_path = export_chunks_json(chunks, output_file)
        self.assertTrue(saved_path.exists())

        reloaded = json.loads(saved_path.read_text(encoding="utf-8"))
        self.assertEqual(reloaded, chunks)


if __name__ == "__main__":
    unittest.main()
