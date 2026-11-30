"""Ingest every PDF in the data/ folder into ChromaDB.  Run: python ingest.py"""
from rag_core import DATA_DIR, get_vectorstore, ingest_pdf

DATA_DIR.mkdir(exist_ok=True)
pdfs = sorted(DATA_DIR.glob("*.pdf"))
if not pdfs:
    raise SystemExit("No PDFs found. Put your PDF files inside the 'data' folder first.")

vs = get_vectorstore()
for pdf in pdfs:
    n = ingest_pdf(pdf, vs)
    print(f"Ingested {pdf.name}: {n} chunks")
print("Done.")