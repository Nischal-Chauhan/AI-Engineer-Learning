"""Week 17 - Document Chunking Pipeline for RAG Fundamentals.

Supports loading and extracting text from `.txt`, `.pdf`, and `.docx` files,
applying light whitespace normalization (preserving casing and punctuation),
splitting text with either fixed-size or recursive character chunking,
attaching rich metadata to every chunk, and exporting results to JSON.

Note: This module intentionally stops at ingestion, chunking, and metadata.
Embeddings, vector databases, retrieval, and LLM generation belong to
Weeks 18-19.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


SUPPORTED_EXTENSIONS = (".txt", ".pdf", ".docx")
DEFAULT_SEPARATORS = ("\n\n", "\n", ". ", " ", "")
SUPPORTED_STRATEGIES = ("fixed", "recursive")


# ==========================================
# 1. PARAMETER VALIDATION
# ==========================================

def validate_chunking_params(
    chunk_size: int,
    chunk_overlap: int,
    strategy: str | None = None,
) -> None:
    """Validate chunk_size, chunk_overlap, and optional strategy name."""
    if isinstance(chunk_size, bool) or not isinstance(chunk_size, int):
        raise ValueError("chunk_size must be an integer.")
    if isinstance(chunk_overlap, bool) or not isinstance(chunk_overlap, int):
        raise ValueError("chunk_overlap must be an integer.")

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0.")
    if chunk_overlap < 0:
        raise ValueError("chunk_overlap cannot be negative.")
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size.")

    if strategy is not None and strategy not in SUPPORTED_STRATEGIES:
        allowed = ", ".join(SUPPORTED_STRATEGIES)
        raise ValueError(
            f"Unsupported chunking strategy '{strategy}'. Choose from: {allowed}."
        )


# ==========================================
# 2. LIGHT TEXT CLEANING
# ==========================================

def clean_text(text: str) -> str:
    """Normalize whitespace while preserving casing, punctuation, and paragraphs."""
    if not text:
        return ""

    # Standardize line endings across Windows/Mac/Linux files.
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")

    # Collapse repeated spaces/tabs inside each line and trim line edges.
    cleaned_lines = [
        re.sub(r"[ \t]+", " ", line).strip()
        for line in normalized.split("\n")
    ]
    normalized = "\n".join(cleaned_lines)

    # Collapse 3+ consecutive newlines down to a single blank line (paragraph break).
    normalized = re.sub(r"\n{3,}", "\n\n", normalized)

    return normalized.strip()


# ==========================================
# 3. DOCUMENT LOADING & TEXT EXTRACTION
# ==========================================

def _extract_txt(path: Path) -> list[dict[str, Any]]:
    """Read a plain-text UTF-8 file as a single segment."""
    try:
        raw_text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError as error:
        raise ValueError(
            f"Could not decode text file '{path.name}' as UTF-8."
        ) from error
    except OSError as error:
        raise RuntimeError(
            f"Failed to read text file '{path.name}': {error}"
        ) from error

    cleaned = clean_text(raw_text)
    if not cleaned:
        raise ValueError(f"Document '{path.name}' is empty.")

    return [{"text": cleaned, "page_number": None}]


def _extract_pdf(path: Path) -> list[dict[str, Any]]:
    """Extract text page by page from a PDF, preserving 1-based page numbers."""
    try:
        from pypdf import PdfReader
        from pypdf.errors import PdfReadError
    except ImportError as error:
        raise ImportError(
            "pypdf is required to read PDF files. "
            "Install it in your active environment before processing PDFs."
        ) from error

    try:
        reader = PdfReader(str(path))
    except (PdfReadError, Exception) as error:
        raise ValueError(
            f"Failed to open or parse PDF '{path.name}': {error}"
        ) from error

    segments: list[dict[str, Any]] = []

    for page_index, page in enumerate(reader.pages, start=1):
        try:
            page_text = page.extract_text() or ""
        except Exception as error:
            raise ValueError(
                f"Failed to extract text from page {page_index} of '{path.name}': {error}"
            ) from error

        cleaned = clean_text(page_text)
        if cleaned:
            segments.append({"text": cleaned, "page_number": page_index})

    if not segments:
        raise ValueError(f"Document '{path.name}' contains no extractable text.")

    return segments


def _extract_docx(path: Path) -> list[dict[str, Any]]:
    """Extract text from a DOCX file while preserving paragraph boundaries."""
    try:
        from docx import Document
    except ImportError as error:
        raise ImportError(
            "python-docx is required to read DOCX files. "
            "Install it in your active environment before processing DOCX files."
        ) from error

    try:
        document = Document(str(path))
    except Exception as error:
        raise ValueError(
            f"Failed to open or parse DOCX '{path.name}': {error}"
        ) from error

    paragraphs = [
        cleaned
        for paragraph in document.paragraphs
        if (cleaned := clean_text(paragraph.text))
    ]

    if not paragraphs:
        raise ValueError(f"Document '{path.name}' contains no extractable text.")

    # Preserve paragraph breaks so recursive chunking can split cleanly on '\n\n'.
    full_text = "\n\n".join(paragraphs)
    return [{"text": full_text, "page_number": None}]


def load_document(file_path: str | Path) -> list[dict[str, Any]]:
    """Load a `.txt`, `.pdf`, or `.docx` file and return cleaned text segments.

    Each returned item is a dictionary:
        {"text": <cleaned text>, "page_number": <int for PDF or None>}
    """
    path = Path(file_path)

    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"File not found: '{path}'")

    extension = path.suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        allowed = ", ".join(SUPPORTED_EXTENSIONS)
        raise ValueError(
            f"Unsupported file format '{extension or '(no extension)'}'. "
            f"Supported formats: {allowed}."
        )

    if extension == ".txt":
        return _extract_txt(path)
    if extension == ".pdf":
        return _extract_pdf(path)
    return _extract_docx(path)


# ==========================================
# 4. CHUNKING STRATEGIES
# ==========================================

def fixed_size_chunk(
    text: str,
    chunk_size: int = 400,
    chunk_overlap: int = 50,
) -> list[str]:
    """Split text into fixed-size character windows with overlap."""
    validate_chunking_params(chunk_size, chunk_overlap)

    cleaned = clean_text(text)
    if not cleaned:
        return []

    if len(cleaned) <= chunk_size:
        return [cleaned]

    chunks: list[str] = []
    step = chunk_size - chunk_overlap
    start = 0

    while start < len(cleaned):
        end = start + chunk_size
        piece = cleaned[start:end].strip()
        if piece:
            chunks.append(piece)

        if end >= len(cleaned):
            break

        start += step

    return chunks


def _recursive_split(
    text: str,
    chunk_size: int,
    separators: tuple[str, ...],
) -> list[str]:
    """Break text into pieces <= chunk_size using natural separators first."""
    if len(text) <= chunk_size:
        return [text] if text.strip() else []

    if not separators:
        return [
            text[i : i + chunk_size]
            for i in range(0, len(text), chunk_size)
            if text[i : i + chunk_size].strip()
        ]

    separator = separators[0]
    remaining_separators = separators[1:]

    if separator == "":
        return [
            text[i : i + chunk_size]
            for i in range(0, len(text), chunk_size)
            if text[i : i + chunk_size].strip()
        ]

    if separator not in text:
        return _recursive_split(text, chunk_size, remaining_separators)

    raw_parts = text.split(separator)
    units: list[str] = []

    for index, part in enumerate(raw_parts):
        # Keep period-space sentences readable by restoring the period.
        if separator == ". " and index < len(raw_parts) - 1:
            part = part + "."
        if part.strip():
            units.append(part.strip())

    pieces: list[str] = []
    for unit in units:
        if len(unit) <= chunk_size:
            pieces.append(unit)
        else:
            pieces.extend(_recursive_split(unit, chunk_size, remaining_separators))

    return pieces


def _extract_word_boundary_overlap(text: str, max_overlap: int) -> str:
    """Return trailing overlap text up to max_overlap chars, preferring a word start.

    Snaps forward past an incomplete leading word so overlap begins cleanly.
    If the overlap slice is a single unbroken word longer than max_overlap,
    a clean word boundary cannot be guaranteed, so it safely falls back to the
    raw trailing slice.
    """
    if not text or max_overlap <= 0:
        return ""

    if len(text) <= max_overlap:
        return text.lstrip()

    start = len(text) - max_overlap
    raw_overlap = text[start:]

    # Already starting on whitespace or immediately after whitespace.
    if text[start - 1].isspace() or raw_overlap[0].isspace():
        return raw_overlap.lstrip()

    # Inside a word: snap forward to the first whitespace boundary.
    match = re.search(r"\s+", raw_overlap)
    if match:
        return raw_overlap[match.end():].lstrip()

    # Fallback: single unbroken word longer than max_overlap.
    return raw_overlap.lstrip()


def _merge_pieces_with_overlap(
    pieces: list[str],
    chunk_size: int,
    chunk_overlap: int,
) -> list[str]:
    """Merge small atomic pieces up to chunk_size, adding safe word-boundary overlap."""
    merged: list[str] = []
    current = ""

    for piece in pieces:
        if not current:
            current = piece
            continue

        candidate = f"{current} {piece}"
        if len(candidate) <= chunk_size:
            current = candidate
            continue

        merged.append(current.strip())

        if chunk_overlap > 0:
            overlap_text = _extract_word_boundary_overlap(current, chunk_overlap)
            # Keep every chunk within chunk_size while preserving overlap context.
            if overlap_text and len(overlap_text) + 1 + len(piece) <= chunk_size:
                current = f"{overlap_text} {piece}"
            elif len(piece) < chunk_size:
                available = chunk_size - len(piece) - 1
                trimmed_overlap = (
                    _extract_word_boundary_overlap(current, available)
                    if available > 0
                    else ""
                )
                current = f"{trimmed_overlap} {piece}".strip() if trimmed_overlap else piece
            else:
                current = piece
        else:
            current = piece

    if current.strip():
        merged.append(current.strip())

    return merged


def recursive_chunk(
    text: str,
    chunk_size: int = 400,
    chunk_overlap: int = 50,
    separators: tuple[str, ...] = DEFAULT_SEPARATORS,
) -> list[str]:
    """Split text along natural boundaries (paragraphs, lines, sentences, words)."""
    validate_chunking_params(chunk_size, chunk_overlap)

    cleaned = clean_text(text)
    if not cleaned:
        return []

    if len(cleaned) <= chunk_size:
        return [cleaned]

    pieces = _recursive_split(cleaned, chunk_size, separators)
    return _merge_pieces_with_overlap(pieces, chunk_size, chunk_overlap)


# ==========================================
# 5. PIPELINE ORCHESTRATOR & METADATA
# ==========================================

def build_chunks(
    file_path: str | Path,
    strategy: str = "recursive",
    chunk_size: int = 400,
    chunk_overlap: int = 50,
) -> list[dict[str, Any]]:
    """Run the full Week 17 pipeline: load -> clean -> chunk -> attach metadata."""
    validate_chunking_params(chunk_size, chunk_overlap, strategy=strategy)

    path = Path(file_path)
    segments = load_document(path)

    raw_chunks: list[dict[str, Any]] = []
    source_name = path.name
    source_stem = path.stem
    file_type = path.suffix.lower()

    for segment in segments:
        segment_text = segment["text"]
        page_number = segment["page_number"]

        if strategy == "fixed":
            chunk_texts = fixed_size_chunk(segment_text, chunk_size, chunk_overlap)
        else:
            chunk_texts = recursive_chunk(segment_text, chunk_size, chunk_overlap)

        for chunk_text in chunk_texts:
            raw_chunks.append(
                {
                    "text": chunk_text,
                    "page_number": page_number,
                }
            )

    total_chunks = len(raw_chunks)
    final_chunks: list[dict[str, Any]] = []

    for index, item in enumerate(raw_chunks):
        chunk_text = item["text"]
        page_number = item["page_number"]

        if page_number is not None:
            chunk_id = f"{source_stem}_p{page_number}_c{index}"
        else:
            chunk_id = f"{source_stem}_c{index}"

        final_chunks.append(
            {
                "chunk_id": chunk_id,
                "text": chunk_text,
                "metadata": {
                    "source": source_name,
                    "file_type": file_type,
                    "page_number": page_number,
                    "strategy": strategy,
                    "chunk_index": index,
                    "total_chunks": total_chunks,
                    "char_count": len(chunk_text),
                },
            }
        )

    return final_chunks


# ==========================================
# 6. JSON EXPORT
# ==========================================

def export_chunks_json(
    chunks: list[dict[str, Any]],
    output_path: str | Path,
) -> Path:
    """Export structured chunk dictionaries to a UTF-8 JSON file."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(chunks, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return path


if __name__ == "__main__":
    print("Week 17 Document Chunking Pipeline module loaded successfully!")
