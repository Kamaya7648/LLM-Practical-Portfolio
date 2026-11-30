"""Terminal chat over your PDFs.  Run: python rag_pipeline.py"""
from rag_core import ask, get_vectorstore

vs = get_vectorstore()
while True:
    q = input("\nAsk a university question (or exit): ").strip()
    if q.lower() in {"exit", "quit"}:
        break
    if not q:
        continue
    answer, docs = ask(q, vs)
    print(f"\nAnswer: {answer}")
    if docs:
        print("\nSources:")
        for d in docs:
            print(f"  - {d.metadata['source']} (page {d.metadata['page']})")