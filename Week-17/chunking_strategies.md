# Week 17: Chunking Strategies & Metadata

> **Goal:** Understand how to break long documents into smaller, meaningful pieces (**chunks**) without losing context—and why **metadata** makes those chunks genuinely useful in a RAG system.

---

## 1. Why Do We Chunk Documents?

Imagine trying to answer one question: *"How many sick leaves do employees get?"* from a 100-page employee handbook.
- Sending the **entire book** wastes tokens, costs more, and buries the answer in irrelevant noise.
- Sending **only one random line** might miss the sentence right before it (*"For full-time employees..."*).

**Chunking** splits a document into right-sized, readable pieces so future retrieval (Weeks 18–19) can pull out *just the right section*.

### Why We Do NOT Use Week 7's Aggressive Cleaning Here
In `Week-07/04_text_cleaning_pipeline.py`, we lowercased text, stripped punctuation, removed stopwords (`"is"`, `"not"`, `"the"`), and stemmed words (`"running" -> "run"`).

For RAG, that hurts accuracy because:
- Removing `"not"` completely flips the meaning of a sentence!
- Removing punctuation destroys sentence boundaries (making splitting harder).
- LLMs and modern embedding models are trained on **natural, properly punctuated text**.

**In Week 17, we only normalize messy whitespace** (e.g., turning `"\r\n"` into `"\n"`, collapsing repeated spaces, and trimming excessive blank lines).

---

## 2. Common Chunking Strategies

| Strategy | How It Works | Pros | Cons | When to Use |
| :--- | :--- | :--- | :--- | :--- |
| **Fixed-Size Character Chunking** | Cuts text every `N` characters (e.g., every 300 chars) with optional overlap. | Simple, fast, predictable chunk lengths. | Can cut right in the middle of a word or sentence. | Quick baselines, very uniform/unstructured logs. |
| **Recursive Character Splitting** | Tries splitting on bigger natural boundaries first (`\n\n` paragraph → `\n` line → `. ` sentence → ` ` word → character). | Keeps paragraphs and sentences intact whenever possible; still enforces `chunk_size`. | Slightly more logic to write than fixed-size. | **Best default** for most RAG documents (`.txt`, `.pdf`, `.docx`). |
| **Sentence-Based Chunking** | Splits on sentence boundaries (`.`, `?`, `!`) and groups sentences until reaching target size. | Never splits mid-sentence. | Sentence detection can trip on abbreviations like `"Dr."` or `"e.g."`. | Clean prose, articles, FAQs. |
| **Paragraph-Based Chunking** | Uses blank lines / DOCX paragraphs as natural chunk boundaries. | Preserves complete ideas cleanly. | Paragraphs can vary wildly (10 chars vs. 5,000 chars). | Well-structured docs like `.docx` reports. |
| **Token-Based Chunking** | Splits by **LLM tokens** (e.g., 256 or 512 tokens) instead of characters. | Matches LLM context window limits directly. | Needs a tokenizer library (like `tiktoken`); slightly slower. | Strict token budgets in production RAG. |
| **Semantic Chunking** *(Optional / Advanced)* | Groups sentences that have similar embedding meaning and splits when the topic shifts. | Very high topic coherence per chunk. | Requires embeddings (slower, higher cost, belongs closer to Week 18+). | Complex multi-topic documents where structure is messy. |

> **What we implement in Week 17:** We build **Fixed-Size Character Chunking** and **Recursive Character Chunking** so you can directly compare naive cutting vs. structure-aware splitting on the exact same document!

---

## 3. Chunk Size & Chunk Overlap

Every chunker revolves around two key settings:

### `chunk_size` (Maximum size of each chunk)
- **Too small** (e.g., 50 chars): Loses surrounding meaning. *"Yes, it is allowed"*—Wait, **what** is allowed?
- **Too large** (e.g., 4,000 chars): Mixes unrelated topics together, making search less precise and wasting prompt tokens.
- **Sweet spot for learning/demos:** `200–500` characters so you can easily read and inspect every chunk. (Real-world systems often use roughly `500–1,500` characters or `200–512` tokens, tuned by testing retrieval quality.)

### `chunk_overlap` (Shared text between consecutive chunks)
Think of **overlap** like reading a long article across two screenshots—you leave a little of the bottom of Screenshot 1 visible at the top of Screenshot 2 so you never lose your place.

**Simple Example:**
Suppose a sentence sits right on the cut boundary:
- Without overlap (`overlap = 0`):
  - Chunk 1: `"...The refund policy applies within"`
  - Chunk 2: `"30 days of purchase with a receipt..."`
  - *(Neither chunk holds the full fact alone!)*
- With overlap (`overlap = 40`):
  - Chunk 1: `"...The refund policy applies within"`
  - Chunk 2: `"The refund policy applies within 30 days of purchase with a receipt..."`
  - *(Chunk 2 preserves the complete rule!)*

### Validation Rules (Safety Guardrails)
1. `chunk_size` must be `> 0`.
2. `chunk_overlap` must be `>= 0`.
3. `chunk_overlap` must be `< chunk_size` (otherwise the chunker would never move forward—infinite loop!).

---

## 4. Metadata & Why It Matters

A chunk is more than just raw text. **Metadata** is the small label attached to every chunk describing *where it came from* and *how it was created*.

Think of it like a **library index card** glued to every photocopy:

```json
{
  "chunk_id": "sample_resume_p1_c0",
  "text": "Name: Rahul Sharma\nSkills: Python, SQL, Excel, Data Analysis...",
  "metadata": {
    "source": "sample_resume.pdf",
    "file_type": ".pdf",
    "page_number": 1,
    "strategy": "recursive",
    "chunk_index": 0,
    "total_chunks": 2,
    "char_count": 112
  }
}
```

### Why Metadata Is Crucial Later (Weeks 18–19)
- **Citations & Trust:** Your Q&A bot can tell users *"According to `sample_resume.pdf`, page 1..."* instead of guessing.
- **Filtering:** You can search *only* inside `.pdf` files or *only* inside a specific document.
- **Debugging:** When an answer looks wrong, `chunk_index`, `strategy`, and `char_count` let you immediately inspect how the text was cut.
- **Deduplication / Re-indexing:** Knowing `source` makes it easy to delete old chunks when a file is updated.

---

## 5. Format-Specific Notes (TXT vs. PDF vs. DOCX)

- **`.txt`:** Usually read as one UTF-8 document. `page_number` is `None` because plain text files don't have pages.
- **`.pdf`:** Extracted **page by page** with `pypdf.PdfReader`. Every chunk created from page 2 keeps `"page_number": 2`.
- **`.docx`:** Extracted **paragraph by paragraph** with `docx.Document`, preserving paragraph breaks (`\n\n`) so recursive chunking respects document structure. `page_number` is `None` because DOCX files don't store fixed page numbers until rendered by a word processor.
