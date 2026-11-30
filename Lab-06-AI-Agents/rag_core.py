"""Shared RAG logic used by ingest.py, rag_pipeline.py and app.py"""
from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

LLM_MODEL = "llama3.2:3b"
EMBED_MODEL = "qwen3-embedding:0.6b"
CHROMA_DIR = "chroma_db"
COLLECTION = "university_docs"
DATA_DIR = Path("data")
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
TOP_K = 5

PROMPT = ChatPromptTemplate.from_template(
    """You are a university assistant. Answer the question using ONLY the context below.
If the answer is not in the context, say "I could not find this in the provided documents."

Context:
{context}

Question: {question}

Answer:"""
)


def get_vectorstore():
    return Chroma(
        collection_name=COLLECTION,
        embedding_function=OllamaEmbeddings(model=EMBED_MODEL),
        persist_directory=CHROMA_DIR,
    )


def ingest_pdf(path, vectorstore, source_name=None):
    """Load one PDF, split into chunks, store in ChromaDB. Re-ingesting replaces old chunks."""
    source_name = source_name or Path(path).name
    pages = PyMuPDFLoader(str(path)).load()
    for p in pages:
        p.metadata = {"source": source_name, "page": p.metadata.get("page", 0) + 1}

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )
    chunks = splitter.split_documents(pages)

    old_ids = vectorstore.get(where={"source": source_name})["ids"]
    if old_ids:
        vectorstore.delete(ids=old_ids)
    if chunks:
        vectorstore.add_documents(chunks)
    return len(chunks)


def list_sources(vectorstore):
    metas = vectorstore.get(include=["metadatas"])["metadatas"]
    return sorted({m["source"] for m in metas if m and "source" in m})


def delete_source(vectorstore, source_name):
    ids = vectorstore.get(where={"source": source_name})["ids"]
    if ids:
        vectorstore.delete(ids=ids)


def ask(question, vectorstore, sources=None):
    """Retrieve top-k chunks (optionally only from chosen PDFs) and generate an answer."""
    flt = {"source": {"$in": list(sources)}} if sources else None
    docs = vectorstore.similarity_search(question, k=TOP_K, filter=flt)
    if not docs:
        return "No documents found. Please ingest or upload a PDF first.", []

    context = "\n\n".join(
        f"[{d.metadata['source']} - page {d.metadata['page']}]\n{d.page_content}"
        for d in docs
    )
    llm = ChatOllama(model=LLM_MODEL, temperature=0)
    answer = (PROMPT | llm).invoke({"context": context, "question": question}).content
    return answer, docs