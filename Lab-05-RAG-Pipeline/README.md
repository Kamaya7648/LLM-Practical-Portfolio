# Lab 05: Retrieval-Augmented Generation (RAG) Pipeline

**Module:** PUSL 3205 Large Language Models and Generative AI
**Status:** Completed

## Objective
Build a local Retrieval-Augmented Generation (RAG) system that answers questions about university documents. The system loads PDFs, splits them into chunks, stores their embeddings in a vector database, retrieves the most relevant chunks for each question, and asks a local LLM to answer using only that retrieved text. The lab task extends the basic chat app so users can upload and query several PDFs of their own.

## Summary

| Item | Value |
|---|---|
| Framework | LangChain |
| LLM | Llama 3.2 3B, run locally with Ollama |
| Embedding model | Qwen3 Embedding 0.6B, run locally with Ollama |
| Vector database | ChromaDB |
| PDF loader | PyMuPDF |
| Interface | Streamlit chat app |
| Knowledge base | NSBM Faculty of Computing *Computing Awards Handbook* |
| Task completed | Multi-PDF upload, per-document search filter and document removal |

Everything runs locally, so no documents or questions leave the computer.

## Folder Structure
```
Lab-05-RAG-Pipeline/
├── README.md
├── requirements.txt
├── rag_core.py          # shared RAG functions: load, chunk, embed, store, retrieve, answer
├── ingest.py            # indexes every PDF in data/ into ChromaDB
├── rag_pipeline.py      # command-line question answering
├── app.py               # Streamlit chat app with multi-PDF upload
├── data/
│   └── COMPUTING AWARD HANDBOOK_MOHE (2).pdf
└── screenshots/       # Figure 01 to Figure 12
```
The ChromaDB database (`chroma_db/`) and the virtual environment (`rag_env/`) are created locally and are not stored in the repository.

## Architecture

```
                 INGESTION (ingest.py / upload in app.py)
 PDF files ──> PyMuPDF loader ──> text chunks ──> Qwen3 embeddings ──> ChromaDB
                                                                          │
                 QUESTION ANSWERING (rag_pipeline.py / app.py)            │
 Question ──> Qwen3 embedding ──> similarity search (top-k chunks) <──────┘
                                         │
                                         v
              prompt = instructions + retrieved chunks + question
                                         │
                                         v
                      Llama 3.2 3B (Ollama) ──> answer + sources (file, page)
```

1. **Load:** each PDF is read page by page, keeping the file name and page number as metadata.
2. **Chunk:** the text is split into overlapping chunks so each piece fits in the model's context.
3. **Embed and store:** every chunk is turned into a vector with Qwen3 Embedding 0.6B and saved in ChromaDB with its metadata.
4. **Retrieve:** a question is embedded with the same model, and ChromaDB returns the most similar chunks.
5. **Generate:** Llama 3.2 3B receives the retrieved chunks and the question, and is instructed to answer only from that text and to say so when the answer is not there.
6. **Cite:** the app shows the source file and page for each retrieved chunk.

## Setup

**1. Create the environment** (Windows PowerShell, Python 3.12):
```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If PowerShell blocks the activation script, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` first.

**2. Install Ollama and pull the models** (from ollama.com):
```powershell
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
```
Opening `http://localhost:11434` in a browser should show "Ollama is running".

**3. Check ChromaDB:**
```powershell
python -c "import chromadb; print('ChromaDB installed successfully')"
```

## How to Run
Run all commands from this folder, with the environment active and Ollama running.

| Step | Command | What it does |
|---|---|---|
| 1 | `python ingest.py` | Indexes every PDF in `data/` into ChromaDB (run this first) |
| 2 | `python rag_pipeline.py` | Ask questions in the terminal; type `exit` to quit |
| 3 | `streamlit run app.py` | Opens the chat app at `http://localhost:8501` |

## Results

### Environment check
| Check | Result |
|---|---|
| `ollama list` | `qwen3-embedding:0.6b` (639 MB) and `llama3.2:3b` (2.0 GB) installed |
| `curl.exe http://localhost:11434` | "Ollama is running" |
| ChromaDB import | "ChromaDB installed successfully" |

![Ollama models](screenshots/Figure%2001%5BOllama%20List%5D.png)

![Ollama running](screenshots/Figure%2002.png)

![ChromaDB check](screenshots/Figure%2003.png)

### Ingestion
The old database was deleted and rebuilt so no chunks were duplicated. The 20-page handbook was split into **40 chunks**.

![Ingestion](screenshots/Figure%2004.png)

### Command-line pipeline (`rag_pipeline.py`)
Asked "How many modules exist in Computer Science?", the system listed modules but mixed up the years, repeated `CS201.3` twice, invented a module with "no name mentioned", and concluded **17**, which is wrong. This question needs counting across a table that the PDF extraction and chunking had broken up (see Observations).

![RAG pipeline](screenshots/Figure%2005.png)

### Chat app: questions on the handbook

| # | Question | Answer from the system | Main source | Correct? |
|---|---|---|---|---|
| 1 | Which degrees are offered by the Faculty of Computing? | Listed all five: MIS (Special), Software Engineering, Computer Science, Computer Networks and Multimedia | Handbook, page 2 | Yes |
| 2 | Does the internship count towards the GPA? | No; it does not count towards the GPA for the award classification, but it counts towards the credit requirement at Level 3 | Handbook, page 11 | Yes, almost word for word |
| 3 | How long is the BSc in Multimedia? | A 3-year degree programme | Handbook, page 18 | Yes |
| 4 | What is the canteen menu? (not in the handbook) | "I could not find this in the provided documents." | Unrelated chunks | Yes, correctly refused |

![Question 1](screenshots/Figure%2006%5BQuestion%2001%5D.png)

![Question 2](screenshots/Figure%2007%5BQuestion%2002%5D.png)

![Question 3](screenshots/Figure%2008%5BQuestion%2003%5D.png)

![Question 4](screenshots/Figure%2009%5BQuestion%2004%5D.png)

### Task: multiple PDFs uploaded by the user
I extended `app.py` so that users can:
- **upload several PDFs at once** from the sidebar, which are saved to `data/` and indexed straight away, with the number of chunks shown for each file;
- **see the list of indexed documents**;
- **choose which documents to search** ("Search in", with an empty selection meaning all documents);
- **remove a document** and its chunks from the database;
- **see the sources** (file name, page and a text preview) for every answer.

| Test | What I did | Result |
|---|---|---|
| Upload | Uploaded `Lab sheet 5 (1).pdf` as a second document and asked "Which embedding model is used in the RAG lab?" | "Qwen3 Embedding 0.6B", with sources from the lab sheet (pages 6, 2 and 3), not the handbook |
| Filter | Selected only the lab sheet in **Search in** and asked "How long is the BSc in Multimedia?" | "I could not find this in the provided documents." All sources came from the lab sheet, so the filter worked: the same question had been answered correctly when searching the handbook |
| Delete | Chose the lab sheet in **Remove a document** and clicked **Delete** | The lab sheet disappeared from the list, leaving only the handbook |

![Upload a second PDF](screenshots/Figure%2010%5BUpload%20documents%5D.png)

![Search filter](screenshots/Figure%2011%5BDocument%20Selection%20%5D.png)

![Delete a document](screenshots/Figure%2012%5BDocument%20deletion%20and%20updating%20document%20list%5D.png)

## Observations
- **Grounded answers:** all three direct fact questions were answered correctly, and each answer showed the page it came from, which makes checking easy. The internship answer repeated the handbook's wording almost exactly.
- **Abstention works:** for the canteen question, and for the Multimedia question when only the lab sheet was searched, the model said it could not find the answer instead of inventing one. This comes from the prompt telling it to answer only from the retrieved text.
- **Retrieval always returns something:** for the canteen question, ChromaDB still returned its four "closest" chunks, which were the same boilerplate sentence ("...contributes to the credit requirement at Level 3") repeated on pages 8, 14 and 17. Similarity search has no "nothing relevant" option, so the prompt is what stopped the model from using them.
- **Tables are a weak point:** the handbook lists modules in tables. Extracted as text, the columns become jumbled lines, and fixed-size chunks (40 chunks for 20 pages) cut tables apart. The counting question therefore produced a confident but wrong answer (17), with duplicated and invented modules.
- **Repeated text across programmes:** every degree in the handbook repeats the same notes, so several near-identical chunks compete for the top results and push out more useful ones.
- **Display issue:** in the sources preview for question 2, the footnote symbol `#` at the start of a chunk was rendered by Streamlit as a large Markdown heading. Showing previews with `st.text` instead of `st.caption` would avoid this.
- **Multi-document support works:** each document keeps its own file name in the metadata, so answers can be traced to the right file, searched separately and removed cleanly.

## Limitations and Possible Improvements
- **Chunking:** section-based or table-aware chunking would keep each module table together.
- **Hybrid retrieval:** adding keyword search (BM25) alongside vector search would help with exact module codes such as `CS106.3`.
- **Reranking:** a reranker could put the most relevant of the retrieved chunks first.
- **Duplicates:** re-running `ingest.py` on the same files can add duplicate chunks, so the database should be cleared or deduplicated first.
- **Evaluation:** a fixed set of questions with reference answers would allow the system to be measured instead of checked by hand.

## Conclusion
I built a fully local RAG system with LangChain, Ollama (Llama 3.2 3B and Qwen3 Embedding 0.6B), ChromaDB and Streamlit that indexed the 20-page university handbook into 40 chunks and answers questions with page-level sources. It answered all three direct fact questions correctly and refused the question the handbook could not answer. I extended the chat app so users can upload, filter and remove their own PDFs, and tested each feature with a second document. The system struggled with counting modules from tables, which shows that RAG quality depends heavily on how documents are extracted and chunked.