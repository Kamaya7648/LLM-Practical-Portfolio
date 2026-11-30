"""Streamlit chat app with multi-PDF upload.  Run: streamlit run app.py"""
import streamlit as st

from rag_core import DATA_DIR, ask, delete_source, get_vectorstore, ingest_pdf, list_sources

st.set_page_config(page_title="University AI Assistant", page_icon="🎓")


@st.cache_resource
def load_vs():
    return get_vectorstore()


vs = load_vs()
DATA_DIR.mkdir(exist_ok=True)

# ---------- Sidebar: upload and manage PDFs ----------
with st.sidebar:
    st.header("📄 Documents")
    uploads = st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True)
    if st.button("Process uploaded PDFs", disabled=not uploads):
        for f in uploads:
            path = DATA_DIR / f.name
            path.write_bytes(f.getbuffer())
            with st.spinner(f"Indexing {f.name}..."):
                n = ingest_pdf(path, vs)
            st.success(f"{f.name}: {n} chunks")

    sources = list_sources(vs)
    st.subheader("Indexed documents")
    if sources:
        selected = st.multiselect("Search in (empty = all)", sources)
        to_delete = st.selectbox("Remove a document", ["-"] + sources)
        if to_delete != "-" and st.button("Delete"):
            delete_source(vs, to_delete)
            st.rerun()
    else:
        selected = []
        st.info("No documents yet. Upload a PDF above.")

# ---------- Chat ----------
st.title("🎓 University AI Assistant")
st.caption("Ask questions based on university documents")

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if question := st.chat_input("Ask your university question..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer, docs = ask(question, vs, selected)
        st.markdown(answer)
        if docs:
            with st.expander("Sources"):
                for d in docs:
                    st.markdown(f"**{d.metadata['source']}** (page {d.metadata['page']})")
                    st.caption(d.page_content[:300] + "...")
    st.session_state.messages.append({"role": "assistant", "content": answer})