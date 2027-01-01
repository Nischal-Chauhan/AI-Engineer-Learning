"""Week 17 Demo: Compare Fixed-Size vs. Recursive Document Chunking.

Runs the Document Chunking Pipeline on:
- Week-17/sample_docs/sample_rag_notes.txt
- Week-15/sample_resume.pdf (if pypdf is installed)
- Week-15/sample_resume.docx (if python-docx is installed)

Prints summary statistics, sample chunks with metadata, and exports
the recursive TXT chunks to Week-17/output/sample_rag_chunks.json.
"""

from pathlib import Path

from chunking_pipeline import build_chunks, export_chunks_json


WEEK_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = WEEK_DIR.parent

SAMPLE_TXT = WEEK_DIR / "sample_docs" / "sample_rag_notes.txt"
SAMPLE_PDF = PROJECT_ROOT / "Week-15" / "sample_resume.pdf"
SAMPLE_DOCX = PROJECT_ROOT / "Week-15" / "sample_resume.docx"
OUTPUT_JSON = WEEK_DIR / "output" / "sample_rag_chunks.json"

CHUNK_SIZE = 280
CHUNK_OVERLAP = 50


def print_chunk_summary(title: str, chunks: list[dict]) -> None:
    """Print readable stats and preview the first two generated chunks."""
    lengths = [chunk["metadata"]["char_count"] for chunk in chunks]
    avg_len = sum(lengths) / len(lengths) if lengths else 0.0

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)
    print(f"Total chunks : {len(chunks)}")
    print(f"Min / Max    : {min(lengths)} / {max(lengths)} chars")
    print(f"Average len  : {avg_len:.1f} chars")

    for chunk in chunks[:2]:
        meta = chunk["metadata"]
        print(f"\n--- {chunk['chunk_id']} ---")
        print(
            f"Metadata: source={meta['source']}, type={meta['file_type']}, "
            f"page={meta['page_number']}, strategy={meta['strategy']}, "
            f"index={meta['chunk_index']}/{meta['total_chunks']}, "
            f"chars={meta['char_count']}"
        )
        print(f"Text:\n{chunk['text']}")


def run_demo() -> None:
    """Execute the Week 17 chunking comparison demo."""
    # 1. Compare Fixed-Size vs Recursive on TXT
    for strategy in ("fixed", "recursive"):
        chunks = build_chunks(
            SAMPLE_TXT,
            strategy=strategy,
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
        )
        print_chunk_summary(
            f"TXT ({SAMPLE_TXT.name}) — strategy='{strategy}'",
            chunks,
        )

        if strategy == "recursive":
            saved_path = export_chunks_json(chunks, OUTPUT_JSON)
            print(f"\nExported recursive TXT chunks to: {saved_path}")

    # 2. Demonstrate PDF and DOCX if optional libraries are available
    for label, sample_path in (("PDF", SAMPLE_PDF), ("DOCX", SAMPLE_DOCX)):
        if not sample_path.exists():
            print(f"\n[Skipped {label}] File not found: {sample_path}")
            continue

        try:
            chunks = build_chunks(
                sample_path,
                strategy="recursive",
                chunk_size=CHUNK_SIZE,
                chunk_overlap=CHUNK_OVERLAP,
            )
            print_chunk_summary(
                f"{label} ({sample_path.name}) — strategy='recursive'",
                chunks,
            )
        except ImportError as error:
            print(f"\n[Skipped {label}] {error}")


if __name__ == "__main__":
    run_demo()
