# Week 17: RAG Fundamentals

> **Goal:** Understand *why* Retrieval-Augmented Generation (RAG) exists, how its full architecture works, and exactly where Week 17 fits inside that pipeline.

---

## 1. What Is RAG?

**RAG** stands for **Retrieval-Augmented Generation**.

In plain English: instead of asking an LLM to answer a question only from memory, we **first look up the most relevant pieces of our own documents**, hand those pieces to the LLM, and ask it to generate an answer using them.

### Real-World Analogy: Open-Book vs. Closed-Book Exam
- **Normal LLM (Closed-Book Exam):** The student answers only from what they memorized during training. If they never saw your notes, or if a rule changed last week, they might forget or guess confidently (**hallucinate**).
- **RAG System (Open-Book Exam):** Before answering, the student flips to the exact right page in your reference book, reads it, and writes an answer grounded in that page—even telling you which page the answer came from.

---

## 2. Why Is RAG Needed?

Standalone LLMs are impressive, but they have four big limitations in real applications:

| Problem with Standalone LLMs | Simple Example | How RAG Helps |
| :--- | :--- | :--- |
| **Knowledge Cutoff** | An LLM doesn't know about updates released after its training date. | Retrieve fresh documents from your database without retraining the model. |
| **Private / Internal Data** | An LLM has never read your company handbook, resume, or college PDF notes. | Index your private files and pass only the relevant chunks at question time. |
| **Hallucinations** | When unsure, an LLM can invent plausible-sounding wrong facts or fake citations. | Ground the LLM in retrieved text and instruct it to answer only from that context. |
| **Context Window Limits** | You cannot paste a 500-page PDF into every prompt (it hits token limits, costs more, and hurts accuracy). | Split large documents into small chunks and send only the top few relevant chunks. |

*(Connection to Week 13: Remember `Week-13/02_tokens_and_context.py`? The **context window** is the LLM's working memory per request. Chunking + retrieval keeps prompts focused and within that limit.)*

---

## 3. RAG vs. Fine-Tuning

Beginners often ask: *"Why not just train the LLM on my documents?"*

| Feature | RAG | Fine-Tuning |
| :--- | :--- | :--- |
| **What it teaches the model** | **Facts & reference knowledge** (what to know right now) | **Style, tone, format & behavior** (how to respond) |
| **Analogy** | Handing someone a reference book | Training someone's habits and speaking style |
| **When data changes** | Update the document & re-chunk (fast, cheap) | Retrain the model (slow, expensive) |
| **Source citations** | Easy—metadata tells you the exact file and page | Hard—knowledge is blended inside model weights |
| **Best use case** | HR policies, product docs, study notes, legal PDFs | Consistent JSON formatting, domain jargon, tone adaptation |

> **Rule of thumb:** If the question is *"What does our latest policy say?"*, use **RAG**. If the question is *"Always reply in the style of a concise medical scribe"*, consider **fine-tuning** (or prompting first!).

---

## 4. Common Real-World RAG Use Cases

- **Internal knowledge assistant:** Employees ask questions over HR policies, onboarding guides, and SOPs.
- **Document Q&A:** Students or researchers upload PDFs/DOCX files and ask targeted questions with page citations.
- **Customer support bot:** Answers from live help-center articles and troubleshooting manuals.
- **Codebase / technical docs helper:** Searches API references and engineering runbooks to answer developer questions.

---

## 5. Complete RAG Architecture (Big Picture)

A full RAG system has two phases: **Ingestion (offline preparation)** and **Querying (online answering)**.

```mermaid
flowchart TD
    subgraph W17["WEEK 17: Document Prep Pipeline (Our Focus Now)"]
        A["1. Document Ingestion (.txt, .pdf, .docx)"] --> B["2. Text Extraction (page/paragraph aware)"]
        B --> C["3. Light Cleaning (normalize whitespace only)"]
        C --> D["4. Chunking (split with size & overlap)"]
        D --> E["5. Metadata Attachment (source, page, chunk_index)"]
    end

    subgraph W18["WEEK 18: Vector Databases (Coming Next)"]
        E --> F["6. Embeddings (convert chunks to vectors)"]
        F --> G["7. Vector Store (index & save vectors)"]
    end

    subgraph W19["WEEK 19: Full RAG System (Coming Next)"]
        Q["User Question"] --> H["8. Query Embedding & Retrieval (Top-K chunks)"]
        G --> H
        H --> I["9. Context Injection (prompt + retrieved chunks)"]
        I --> J["10. LLM Generation (grounded answer + citations)"]
    end
```

### Separating Week 17 from Future Weeks

| Stage | Component | Belongs To | Already Seen Earlier? |
| :--- | :--- | :---: | :--- |
| Document loading & text extraction | Read `.txt`, `.pdf`, `.docx` safely | **Week 17** | Partially (`Week-15/resume_parser.py`) |
| Light whitespace normalization | Keep casing & punctuation intact | **Week 17** | Contrast with `Week-07` aggressive cleaning |
| Chunking + overlap | Split large docs into meaningful pieces | **Week 17** | New in Week 17 |
| Metadata preservation | Attach filename, page, chunk ID, char count | **Week 17** | New in Week 17 |
| Embeddings | Turn text chunks into numeric vectors | **Week 18** | Previewed in `Week-08/04_real_embeddings.py` |
| Vector database | Store and search vectors quickly at scale | **Week 18** | New in Week 18 |
| Retrieval & context injection | Find top-K chunks and insert into prompt | **Week 19** | Similarity previewed in `Week-08/05_semantic_search.py` |
| Grounded LLM generation | Call LLM with context + safety rules | **Week 19** | API & guardrails from `Week-13` & `Week-16` |

> **Important Week 17 Scope:** We do **not** call any embedding model, vector database, or LLM API in Week 17. Our job this week is to make the **document ingestion and chunking foundation** clean, reliable, and well-tested.
