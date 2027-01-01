# Week 17: RAG Fundamentals & Document Chunking Pipeline

This folder contains Week 17 of the 6-month AI Engineer Roadmap: learning **RAG fundamentals**, comparing **chunking strategies**, and building a tested **Document Chunking Pipeline** for `.txt`, `.pdf`, and `.docx` files.

> **Scope note:** Week 17 intentionally covers **ingestion, text extraction, light cleaning, chunking, and metadata**. Embeddings, vector databases, retrieval, and LLM generation are implemented in **Weeks 18–19**.

---

## Files in This Folder

| File | Purpose |
| :--- | :--- |
| `rag_fundamentals.md` | Beginner-friendly notes on RAG, why it exists, RAG vs. fine-tuning, and full architecture diagram |
| `chunking_strategies.md` | Comparison of chunking strategies, `chunk_size`/`chunk_overlap` tradeoffs, and metadata |
| `chunking_pipeline.py` | Reusable pipeline supporting `.txt`, `.pdf` (page-level), and `.docx` (paragraph-aware) |
| `demo_chunking.py` | CLI demo comparing fixed-size vs. recursive chunking and exporting JSON output |
| `test_chunking_pipeline.py` | Automated `unittest` suite covering extraction, chunking, overlap, metadata, errors, and JSON export |
| `sample_docs/sample_rag_notes.txt` | Clean multi-paragraph sample document for testing and demos |

---

## How to Run (PowerShell)

Use your active Python environment (with `pypdf` and `python-docx` installed for PDF/DOCX support):

```powershell
cd Week-17

# Run the demo
python demo_chunking.py

# Run the unit test suite
python -m unittest discover -s . -p "test_*.py" -v
```
