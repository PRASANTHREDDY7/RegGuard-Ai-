# 🛡️ RegGuard AI

**An AI compliance assistant that checks a company's policies against real SEC cybersecurity and customer-data rules.**

It answers questions with citations, finds gaps between internal policies and SEC rules, and explains what changed between policy versions. Everything runs locally: no API keys, and no data leaves the machine.

> ABC Financial Services is a **fictional company** created for testing. This is a learning project, not legal advice.

---

##  Features

| Feature | What it does |
|---|---|
| **Chat with citations** | Ask questions in plain English and get answers grounded in SEC documents, with sources and page numbers |
| **Chat memory** | Understands follow-ups ("What about vendors?") by rewriting them into full questions before searching |
| **Gap finder** | Compares each policy line with the SEC rules and flags **GAP** or **OK** |
| **Version compare** | Shows exactly what changed between the 2023 and 2025 policy versions (difflib) and explains it (LLM) |
| **Abstention** | Says "I could not find this in the documents" instead of guessing |


## 🏗️ How it works

```
SEC website ──► download ──► read (PDF/HTML/TXT) ──► chunk (200 words) ──► embed (bge-small) ──► Qdrant
                                                                                                    │
User question ──► rewrite follow-up ──► search ◄────────────────────────────────────────────────────┘
                                          │
                                          ▼
                              top 5 chunks + question ──► LLM (Qwen3 via Ollama) ──► answer + [1] citations
```

## 📚 Data

**Real SEC documents (5):**
| Year | Document | Key requirement |
|---|---|---|
| 2011 | CF Disclosure Guidance Topic No. 2 | First cyber disclosure guidance (withdrawn in 2025) |
| 2018 | Commission Statement on Cybersecurity Disclosures | Expanded guidance |
| 2023 | Cybersecurity Final Rule (33-11216) | Disclose material incidents within **4 business days** (Form 8-K Item 1.05) |
| 2000 | Regulation S-P | Customer privacy rule |
| 2024 | Regulation S-P Amendments (34-100155) | Notify customers within **30 days**; service providers notify within **72 hours** |

**Fictional company policies (8):** 4 policies (cybersecurity disclosure, customer breach notification, incident response, vendor security), each in a **2023 and 2025 version**, with **6 intentionally hidden gaps** and a hidden answer key for testing.

---

## 📊 Results

### Search quality (18 test questions)
| Method | Recall@5 | MRR |
|---|---|---|
| Vector search | 94% | 0.88 |
| Hybrid (BM25 + vector, RRF) | 94% | 0.88 |
| Hybrid + cross-encoder re-rank | 94% | 0.82 |

**Finding:** on this test set, vector search alone was already strong. Hybrid search matched it, and re-ranking slightly lowered MRR. I measured each technique instead of assuming it helps. The one consistent miss (the 2011 guidance) happens because the 2023 rule quotes the 2011 guidance many times, so it outranks the smaller original document.

### Gap finder (9 labeled policy lines)
| Metric | Result |
|---|---|
| Real gaps found (recall) | **6 / 6 (100%)** |
| False alarms | 2 / 3 |
| Precision | 75% |

**Finding:** it never misses a real gap, but it is slightly over-cautious, flagging lines that match the rule but have less detail.

---

## 🛠️ Tech stack

| Part | Tool |
|---|---|
| Framework | LangChain |
| Document loading | PyMuPDF, BeautifulSoup |
| Embeddings | `BAAI/bge-small-en-v1.5` (Hugging Face) |
| Vector database | Qdrant (local mode) |
| Keyword search | BM25 |
| Re-ranker | `BAAI/bge-reranker-base` (cross-encoder) |
| LLM | Qwen3 via Ollama (runs locally) |
| Web app | Streamlit |
| Deployment | Docker + Docker Compose |

---

## 🚀 How to run

### Option 1: Docker (easiest)
Requires [Docker Desktop](https://www.docker.com/products/docker-desktop/).

```bash
git clone https://github.com/PRASANTHREDDY7/RegGuard-Ai-.git
cd RegGuard-Ai-
docker compose up -d --build
docker compose exec ollama ollama pull qwen3:4b-instruct
```
Open **http://localhost:8501**

### Option 2: Run locally
Requires Python 3.12, [uv](https://docs.astral.sh/uv/) and [Ollama](https://ollama.com).

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt
ollama pull qwen3:8b
cp .env.example .env            # add your name + email for sec.gov
python download_sec.py          # download SEC documents
python build_index.py           # build the vector database
streamlit run app.py
```

### Run the evaluations
```bash
python evaluate.py      # search quality: Recall@5 and MRR
python gap_score.py     # gap finder vs. answer key
```

---

## 📁 Project structure

```
├── app.py                 Streamlit web app (chat, gap check, version compare)
├── config.py              all settings in one place
├── llm.py                 the LLM (one place to swap models)
├── download_sec.py        downloads SEC documents
├── read_documents.py      reads PDF / HTML / TXT
├── chunk_documents.py     splits text into chunks
├── build_index.py         embeds chunks into Qdrant
├── search.py              vector search
├── hybrid_search.py       BM25 + vector search
├── rerank_search.py       hybrid + cross-encoder re-ranking
├── ask.py                 question → answer with citations
├── evaluate.py            scores search methods
├── gap_check.py           checks one policy line against SEC rules
├── gap_score.py           scores the gap finder against the answer key
├── version_compare.py     compares policy versions
├── Dockerfile, docker-compose.yml
└── data/
    ├── policies/          fictional ABC Financial policies (2023 + 2025)
    ├── qdrant_db/         vector database
    ├── test_questions.json
    └── gap_answer_key.json
```

## 🔮 Future improvements
- Harder test questions (exact codes, version-specific questions) to better separate the search methods
- Metadata filtering by date and document status (e.g. exclude withdrawn guidance)
- Role-based access control for confidential policies
- Larger evaluation set for the gap finder