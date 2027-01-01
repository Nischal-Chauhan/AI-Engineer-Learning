# AI Engineer Learning Journey

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Gemini API](https://img.shields.io/badge/Google%20Gemini-Gen%20AI%20SDK-2864E8?style=flat-square&logo=google&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=flat-square&logo=scikit-learn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=flat-square&logo=pandas&logoColor=white)
![ReportLab](https://img.shields.io/badge/ReportLab-PDF%20Reports-101B35?style=flat-square)

A structured 6-month learning portfolio documenting my progression from Python fundamentals and classical Machine Learning to LLM applications and Generative AI engineering.

---

## About This Repository

This repository serves as a central record of hands-on exercises, mini-projects, and end-to-end applications built across a 24-week AI Engineering roadmap. Every week focuses on writing clean, testable Python code and applying concepts to practical workflows—from data cleaning and regression modeling to prompt engineering and AI-powered web apps.

---

## Learning Progress Overview

| Phase | Weeks | Focus Area | Status |
| :--- | :--- | :--- | :--- |
| **Phase 1: Foundations** | Weeks 1–4 | Python fundamentals, data structures, file I/O, Git & GitHub | Completed |
| **Phase 2: Data & NLP** | Weeks 5–8 | Pandas, data cleaning, NLTK text processing, embeddings & similarity | Completed |
| **Phase 3: Machine Learning** | Weeks 9–12 | Supervised learning, core algorithms, model evaluation, regression project | Completed |
| **Phase 4: Generative AI & Prompt Engineering** | Weeks 13–14 | LLM fundamentals, Gemini API chatbot, structured prompt engineering | Completed |
| **Phase 5: AI Application Engineering** | Week 15 | **TalentIQ — AI Resume Reviewer** (Streamlit + Gemini + ReportLab) | Completed |
| **Phase 6: Responsible AI** | Week 16 | **Safer Gemini CLI Chatbot** (system instructions, guardrails, mocked tests) | Completed |
| **Phase 7: RAG Fundamentals** | Week 17 | **Document Ingestion & Chunking Pipeline** (`.txt`, `.pdf`, `.docx`, metadata, 18 passing tests) | Completed |
| **Phase 8: Advanced AI Systems** | Weeks 18–24 | Embeddings, vector stores, retrieval & generation, AI agents, APIs, evaluation, and deployment | Upcoming |

---

## Technology Stack

| Category | Tools & Libraries |
| :--- | :--- |
| **Language & Core** | Python 3.13, `unittest`, `json`, `csv`, `pathlib`, `python-dotenv` |
| **Data & Visualization** | Pandas, NumPy, OpenPyXL, Matplotlib, Seaborn |
| **Machine Learning** | Scikit-learn, Joblib |
| **NLP & Embeddings** | NLTK, Sentence-Transformers, PyTorch (CPU / CUDA) |
| **Generative AI** | Google Gen AI SDK (`google-genai`), Google Gemini API |
| **Web UI & Documents** | Streamlit, `pypdf`, `python-docx`, ReportLab |
| **Version Control** | Git, GitHub |

---

## Featured Projects

### 1. TalentIQ — AI Resume Reviewer (`Week-15/` — Completed)
A SaaS-style Streamlit application that evaluates resumes against target job descriptions using the Gemini API (`gemini-3.5-flash-lite`).

- **SaaS Interface:** Multi-page workspace (`Dashboard`, `Resume Analysis`, and a `Resume Builder` placeholder) with persistent **Light and Dark themes**.
- **Document Parsing:** Extracts text from uploaded **PDF** (`pypdf`) and **DOCX** (`python-docx`) resumes.
- **AI Evaluation:** Generates structured JSON analysis with match score, matched skills, missing skills, strengths, weaknesses, and actionable recommendations.
- **PDF Report Export:** Builds a formatted multi-section PDF report using **ReportLab Platypus**.
- **Session History:** Tracks analyses run during the active session and allows restoring previous results, filenames, and job descriptions.

*Status: Completed — `Resume Builder` is included as a Phase 2+ placeholder.*

---

### 2. Student Performance Prediction (Week 12 — Completed)
End-to-end regression project predicting students' final grades using the UCI Student Performance dataset.

- **Repository:** [Nischal-Chauhan/Student-Performance-Prediction](https://github.com/Nischal-Chauhan/Student-Performance-Prediction)
- **Workflow:** Exploratory data analysis, preprocessing, model comparison (Linear Regression, Random Forest, Gradient Boosting, Decision Tree), `GridSearchCV` hyperparameter tuning, and Joblib model persistence.
- **Best Model Results (Tuned Random Forest Regressor):**
  - **MAE:** `2.99`
  - **RMSE:** `3.76`
  - **R² Score:** `0.312`

*Note: Predictive performance is limited and intended for learning purposes rather than real-world student assessment.*

---

### 3. Prompt-Engineered Text Summarizer (`Week-14/01_prompt_summarizer.py` — Completed)
AI text summarizer built with the Google Gen AI SDK using structured prompting.

- Supports short (1–2 sentences), medium (3–5 sentences), and detailed (6–8 sentences) summaries.
- Enforces **exactly 3 key points** in structured **JSON** output.
- Includes input validation and automatic retry handling on temporary `503` API errors.

---

### 4. Gemini Interactive Chatbot (`Week-13/03_gemini_chatbot.py` — Completed)
Interactive command-line chatbot connected to the Google Gemini API using `google-genai` and `.env`-based secret management.

---

## Six-Month Learning Roadmap (Weeks 1–24)

### Completed Weeks (Weeks 1–17)

| Week | Topic | Key Deliverable / Folder | Status |
| :--- | :--- | :--- | :--- |
| **01** | Python Fundamentals | [`Week-01/`](Week-01/) — Variables, conditionals, loops, number guessing game | Completed |
| **02** | Functions & Data Structures | [`Week-02/`](Week-02/) — Functions, lists, dicts, tuples, sets, marks analyzer, to-do list | Completed |
| **03** | Writing Real Python Code | [`Week-03/`](Week-03/) — Modules, file I/O, error handling, debugging, CSV reader | Completed |
| **04** | Git & GitHub | [`Week-04/`](Week-04/) — Branching & workflow practice | Completed |
| **05** | Data Handling with Pandas | [`Week-05/`](Week-05/) — DataFrames, Excel I/O, student & Iris dataset analysis | Completed |
| **06** | Data Cleaning & Preparation | [`Week-06/`](Week-06/) — Missing values, duplicates, feature creation, scaling | Completed |
| **07** | Text Processing Basics | [`Week-07/`](Week-07/) — Tokenization, stopwords, stemming, lemmatization (NLTK) | Completed |
| **08** | Embeddings & Similarity | [`Week-08/`](Week-08/) — Vectors, cosine similarity, Bag-of-Words, semantic search | Completed |
| **09** | ML Foundations | [`Week-09/`](Week-09/) — `train_test_split`, Logistic Regression pass/fail model | Completed |
| **10** | Core ML Algorithms | [`Week-10/`](Week-10/) — Linear/Logistic Regression, KNN, Decision Trees, model comparison | Completed |
| **11** | Model Evaluation | [`Week-11/`](Week-11/) — Precision, Recall, F1, Confusion Matrix, 5-fold CV, error analysis | Completed |
| **12** | End-to-End ML Project | [Student Performance Prediction](https://github.com/Nischal-Chauhan/Student-Performance-Prediction) — UCI regression pipeline | Completed |
| **13** | LLM Fundamentals & Chatbot | [`Week-13/`](Week-13/) — Tokens, context windows, Gemini API chatbot | Completed |
| **14** | Prompt Engineering | [`Week-14/`](Week-14/) — Role/few-shot prompting, JSON outputs, retry logic | Completed |
| **15** | AI Resume Reviewer (TalentIQ) | [`Week-15/`](Week-15/) — Streamlit SaaS UI, PDF/DOCX parser, Gemini analyzer, PDF export | Completed |
| **16** | Responsible AI — Safer Gemini CLI Chatbot | [`Week-16/`](Week-16/) — System instructions, injection checks, guardrails, 12 passing unit tests | Completed |
| **17** | RAG Fundamentals & Document Chunking Pipeline | [`Week-17/`](Week-17/) — Document ingestion (`.txt`, `.pdf`, `.docx`), light cleaning, fixed-size & recursive chunking, metadata, 18 passing unit tests | Completed |

### Upcoming Roadmap (Weeks 18–24)

| Weeks | Planned Focus Areas | Status |
| :--- | :--- | :--- |
| **18** | Embeddings & Vector Stores | Upcoming |
| **19** | Retrieval & Generation (Full RAG System) | Upcoming |
| **20–21** | AI agents, tool calling, and backend API development (FastAPI) | Upcoming |
| **22–24** | LLM evaluation, containerization, deployment, and capstone portfolio polish | Upcoming |

---

## Detailed Weekly Learning Notes

<details>
<summary><strong>Phase 1: Python & Git Foundations (Weeks 1–4)</strong></summary>

#### Week 1: Python Fundamentals (`Week-01/`) — Completed
- `Week-01/01_variables_and_types.py` — Variables and basic data types
- `Week-01/02_input_and_calculations.py` — User input and arithmetic operations
- `Week-01/03_marks_checker.py` — `if`, `elif`, and `else` conditions
- `Week-01/04_multiplication_table.py` — `for` loop and `range`
- `Week-01/05_while_loop.py` — `while` loop and countdown
- `Week-01/06_number_guessing_game.py` — Number guessing game with hints

#### Week 2: Functions & Data Structures (`Week-02/`) — Completed
- `Week-02/01_functions.py` — Functions, arguments, return values, and scope
- `Week-02/02_lists.py` — Lists, indexing, updating, adding, counting, and looping
- `Week-02/03_dictionaries.py` — Key-value pairs
- `Week-02/04_tuples.py` — Tuples and indexing
- `Week-02/05_sets.py` — Unique values and adding items
- `Week-02/06_student_marks_analyzer.py` — Average, highest/lowest marks, and pass/fail result
- `Week-02/07_todo_list.py` — Add and display tasks

#### Week 3: Writing Real Python Code (`Week-03/`) — Completed
- `Week-03/01_modules_and_imports.py` — Built-in `math` and `random` modules
- `Week-03/02_file_handling.py` — Reading and writing `Week-03/learning_note.txt`
- `Week-03/03_error_handling.py` — Handling invalid input with `try` / `except`
- `Week-03/04_debugging_practice.py` — Finding and fixing variable name errors
- `Week-03/05_csv_reader.py` — Reading `Week-03/students.csv` and computing summary stats

#### Week 4: Git and GitHub (`Week-04/`) — Completed
- `Week-04/01_git_branch_practice.md` — Git branches and basic workflow practice

</details>

<details>
<summary><strong>Phase 2: Data Handling, NLP & Embeddings (Weeks 5–8)</strong></summary>

#### Week 5: Data Handling with Pandas (`Week-05/`) — Completed
- `Week-05/01_pandas_intro.py` — DataFrames, CSV loading, filtering, sorting, and grouping
- `Week-05/02_excel_reader.py` — Exporting CSV data to Excel (`Week-05/students.xlsx`) and reading Excel files
- `Week-05/03_student_data_analysis.py` — Analyzing `Week-05/students.csv` with Pandas
- `Week-05/04_iris_dataset_analysis.py` — Exploring `Week-05/iris.csv`
- *Iris dataset source: R. A. Fisher (1936), [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris), CC BY 4.0.*

#### Week 6: Data Cleaning & Preparation (`Week-06/`) — Completed
- `Week-06/01_inspect_messy_data.py` — Inspecting missing values and duplicate rows in `Week-06/messy_students.csv`
- `Week-06/02_clean_student_data.py` — Removing missing/duplicate records and adding a pass/fail feature
- `Week-06/03_fill_missing_marks.py` — Imputing missing marks using the mean
- `Week-06/04_student_data_cleaning_project.py` — End-to-end cleaning, feature creation, scaling, and exporting `Week-06/final_cleaned_students.csv`

#### Week 7: Text Processing Basics (`Week-07/`) — Completed
- `Week-07/01_text_basics.py` — Lowercasing, punctuation removal, tokenization, and stopwords
- `Week-07/02_stemming.py` — Porter stemming
- `Week-07/03_lemmatization.py` — Converting words to dictionary base forms
- `Week-07/04_text_cleaning_pipeline.py` — Text-cleaning pipeline using NLTK
- **NLTK Setup:** `python -m nltk.downloader stopwords wordnet`

#### Week 8: Embeddings & Similarity (`Week-08/`) — Completed
- `Week-08/01_vectors.py` — Representing words as numerical vectors
- `Week-08/02_cosine_similarity.py` — Comparing vectors with cosine similarity
- `Week-08/03_bag_of_words.py` — Word-count vectors and text comparison
- `Week-08/04_real_embeddings.py` — Generating sentence embeddings with a pretrained model
- `Week-08/05_semantic_search.py` — Finding the closest sentence to a query
- *Note: First run downloads the public model (cached locally) and uses CUDA if an NVIDIA GPU is available, otherwise falling back to CPU.*

</details>

<details>
<summary><strong>Phase 3: Classical Machine Learning (Weeks 9–12)</strong></summary>

#### Week 9: Machine Learning Foundations (`Week-09/`) — Completed
- Covered supervised vs. unsupervised learning, `train_test_split()`, Logistic Regression, `model.fit()`, `model.predict()`, and accuracy score.
- Files: `Week-09/01_train_test_split.py`, `Week-09/02_student_ml_project.py`, `Week-09/03_train_student_model.py`.
- *Note: Uses a small sample dataset for learning purposes; accuracy is not representative of real-world performance.*

#### Week 10: Core Machine Learning Algorithms (`Week-10/`) — Completed
- Covered Linear Regression, Logistic Regression, K-Nearest Neighbors (KNN), and Decision Trees using Pandas, NumPy, and Scikit-learn.
- Files: `Week-10/01_linear_regression.py` through `Week-10/06_student_performance_prediction.py`.
- *Note: Small sample datasets used for educational purposes.*

#### Week 11: Model Evaluation (`Week-11/`) — Completed
- Covered Accuracy, Precision, Recall, F1 Score, Confusion Matrix, 5-Fold Cross-Validation, and Error Analysis.
- Files: `Week-11/01_model_evaluation_metrics.py` through `Week-11/04_model_evaluation_report.py`.
- *Note: Small sample dataset used for learning purposes.*

#### Week 12: Student Performance Prediction Project — Completed
- Dedicated repository: [Student-Performance-Prediction](https://github.com/Nischal-Chauhan/Student-Performance-Prediction)
- Compared Linear Regression, Random Forest Regressor, Gradient Boosting Regressor, and Decision Tree Regressor on the UCI Student Performance dataset.
- Best model (Tuned Random Forest Regressor): **MAE: `2.99`**, **RMSE: `3.76`**, **R²: `0.312`**.

</details>

<details>
<summary><strong>Phase 4: Generative AI & Prompt Engineering (Weeks 13–14)</strong></summary>

#### Week 13: LLM Fundamentals & Gemini Chatbot (`Week-13/`) — Completed
- Covered LLM inference, tokens, context windows, hallucinations/limitations, API error handling, and request timeouts.
- Files: `Week-13/01_llm_fundamentals.py`, `Week-13/02_tokens_and_context.py`, `Week-13/03_gemini_chatbot.py`.
- Uses `google-genai` and `python-dotenv` with API keys stored in a local `.env` file (excluded by `.gitignore`).

#### Week 14: Prompt Engineering (`Week-14/`) — Completed
- Covered role-based prompting, few-shot prompting, structured JSON outputs, dynamic prompt generation, and automatic retry on `503` errors.
- File: `Week-14/01_prompt_summarizer.py`.

</details>

<details>
<summary><strong>Phase 5: AI Application Engineering — TalentIQ (Week 15 — Completed)</strong></summary>

#### Week 15: TalentIQ — AI Resume Reviewer (`Week-15/`) — Completed
- `Week-15/app.py` — Streamlit SaaS UI with Light/Dark themes, Dashboard, Resume Analysis, session history, and a `Resume Builder` placeholder
- `Week-15/resume_parser.py` — PDF (`pypdf`) and DOCX (`python-docx`) text extraction
- `Week-15/ai_analyzer.py` — Gemini API (`gemini-3.5-flash-lite`) structured JSON analysis and validation
- `Week-15/report_generator.py` — ReportLab Platypus PDF report generation
- `Week-15/test_resume_parser.py`, `Week-15/test_ai_analyzer.py` — Unit test suite (`unittest`)

</details>

<details>
<summary><strong>Phase 6: Responsible AI — Safer Gemini CLI Chatbot (Week 16 — Completed)</strong></summary>

#### Week 16: Responsible AI — Safer Gemini CLI Chatbot (`Week-16/`) — Completed
- `Week-16/safe_chatbot.py` — Safer Gemini CLI chatbot implementing system instructions, prompt-injection checks, input validation (empty & 1,500-character limit), delimiter escaping (`<user_input>...</user_input>`), and sanitized error handling
- `Week-16/test_safe_chatbot.py` — Mocked `unittest` suite with 12 passing unit tests covering normal flow, guardrails, delimiter neutralization, `EOFError` cleanup, and error sanitization
- Reuses the existing `Week-13/.venv` virtual environment and dependencies (`google-genai`, `python-dotenv`)

</details>

<details>
<summary><strong>Phase 7: RAG Fundamentals — Document Ingestion & Chunking Pipeline (Week 17 — Completed)</strong></summary>

#### Week 17: RAG Fundamentals, Document Ingestion & Chunking Pipeline (`Week-17/`) — Completed
- [`Week-17/README.md`](Week-17/README.md) — Overview, folder guide, scope note, and PowerShell run instructions
- [`Week-17/rag_fundamentals.md`](Week-17/rag_fundamentals.md) — RAG fundamentals, RAG vs. fine-tuning, use cases, and full RAG architecture diagram (Weeks 17–19)
- [`Week-17/chunking_strategies.md`](Week-17/chunking_strategies.md) — Chunking strategy comparison, `chunk_size`/`chunk_overlap` tradeoffs, metadata design, and format notes
- `Week-17/chunking_pipeline.py` — Reusable pipeline for `.txt`, `.pdf` (page-level), and `.docx` (paragraph-aware) ingestion, light whitespace cleaning, fixed-size & recursive chunking with word-boundary overlap, metadata attachment, and JSON export
- `Week-17/demo_chunking.py` — CLI demo comparing fixed-size vs. recursive chunking and exporting `Week-17/output/sample_rag_chunks.json` from `Week-17/sample_docs/sample_rag_notes.txt`
- `Week-17/test_chunking_pipeline.py` — Automated `unittest` suite with 18 passing tests covering extraction, chunking, overlap, metadata, validation, error handling, and JSON export

</details>

---

## Repository Structure

```text
AI-Engineer-Learning-GitHub/
├── .gitignore
├── README.md
├── requirements.txt
├── requirements-gpu.txt
├── Week-01/                # Python fundamentals
├── Week-02/                # Functions & data structures
├── Week-03/                # Modules, file I/O, error handling, CSV
├── Week-04/                # Git & GitHub workflow notes
├── Week-05/                # Pandas & Excel/CSV/Iris analysis
├── Week-06/                # Data cleaning & preparation
├── Week-07/                # NLTK text processing pipeline
├── Week-08/                # Embeddings & semantic search
├── Week-09/                # ML foundations (Logistic Regression)
├── Week-10/                # Core ML algorithms & comparisons
├── Week-11/                # Model evaluation & cross-validation
├── Week-13/                # LLM fundamentals & Gemini chatbot
├── Week-14/                # Prompt engineering summarizer
├── Week-15/                # TalentIQ — AI Resume Reviewer
├── Week-16/                # Responsible AI — Safer Gemini CLI Chatbot
└── Week-17/                # RAG fundamentals & document chunking pipeline
```

*(Week 12 is hosted in its own repository: [Student-Performance-Prediction](https://github.com/Nischal-Chauhan/Student-Performance-Prediction).)*

---

## Installation & Setup

### 1. Clone the Repository
```powershell
git clone https://github.com/Nischal-Chauhan/AI-Engineer-Learning.git
cd AI-Engineer-Learning
```

### 2. Create & Activate a Virtual Environment (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install Core Dependencies (Weeks 5–8)

**CPU / Standard:**
```powershell
pip install -r requirements.txt
```
Installs `pandas==3.1.0`, `openpyxl==3.1.5`, `nltk==3.10.4`, and `sentence-transformers==6.2.0`.

**NVIDIA GPU (Optional — CUDA):**
```powershell
pip install -r requirements-gpu.txt
```
Inherits `requirements.txt` and installs the CUDA-enabled PyTorch build (`torch==2.14.1` via the `cu132` index). Requires compatible NVIDIA GPU hardware and up-to-date NVIDIA drivers.

### 4. Install Project-Specific Dependencies (Weeks 13–16)
The root `requirements.txt` does not include the Generative AI, Streamlit, or document-processing packages used in Weeks 13–16.

**Weeks 13–14 & Week 16 (Gemini Chatbots & Prompt Summarizer):**
Week 16 reuses the existing `Week-13/.venv` virtual environment and dependencies:
```powershell
pip install google-genai==3.3.0 python-dotenv==1.2.4
```

**Week 15 (TalentIQ — AI Resume Reviewer):**
```powershell
pip install streamlit==1.67.0 google-genai==3.3.0 pypdf==7.1.1 python-docx==1.2.0 reportlab==5.1.0 python-dotenv==1.2.4
```

### 5. Configure Environment Variables (Weeks 13–16)
Projects using the Google Gemini API load `GEMINI_API_KEY` from `Week-13/.env` (excluded from Git via `.gitignore`):
```env
GEMINI_API_KEY=your_api_key_here
```
> **Security Note:** Never commit `.env` files, API keys, or credentials to version control.

### 6. Run Applications & Unit Tests

**TalentIQ (Week 15):**
```powershell
cd Week-15
..\Week-13\.venv\Scripts\streamlit.exe run app.py
..\Week-13\.venv\Scripts\python.exe -m unittest discover -s . -p "test_*.py" -v
```

**Safer Gemini CLI Chatbot (Week 16):**
```powershell
cd Week-16
..\Week-13\.venv\Scripts\python.exe safe_chatbot.py
..\Week-13\.venv\Scripts\python.exe -m unittest discover -s . -p "test_*.py" -v
```

---

## Future Learning Goals

- Build Retrieval-Augmented Generation (RAG) pipelines for grounded document Q&A.
- Develop tool-using AI agents and backend inference services with FastAPI.
- Practice systematic LLM evaluation, prompt testing, and containerization with Docker.
- Expand the portfolio with production-ready AI systems.
