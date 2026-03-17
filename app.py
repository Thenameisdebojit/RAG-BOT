import streamlit as st
import tempfile

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.chat_models import ChatOllama

from langchain_classic.chains import RetrievalQA


# -------------------------
# PAGE CONFIG
# -------------------------

st.set_page_config(
    page_title="Ultimate RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Ultimate RAG Chatbot")
st.write("Ask questions about your uploaded PDF.")

# -------------------------
# SIDEBAR
# -------------------------

st.sidebar.header("📚 Upload Knowledge Base")

uploaded_file = st.sidebar.file_uploader(
    "Upload a PDF document",
    type="pdf"
)

st.sidebar.markdown("""
### Tech Stack
- LangChain
- FAISS Vector DB
- BGE Embeddings
- Mistral (Ollama)
- Streamlit
""")

# -------------------------
# BUILD VECTOR DATABASE
# -------------------------

@st.cache_resource
def build_vector_store(pdf_path):

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en"
    )

    vectordb = FAISS.from_documents(
        chunks,
        embeddings
    )

    return vectordb


# -------------------------
# LOAD LLM
# -------------------------

@st.cache_resource
def load_llm():

    llm = ChatOllama(
        model="mistral",
        temperature=0.2
    )

    return llm


# -------------------------
# MAIN APP
# -------------------------

if uploaded_file:

    # Save uploaded file temporarily
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        pdf_path = tmp.name

    st.success("✅ PDF uploaded successfully!")

    # Build vector database
    vectordb = build_vector_store(pdf_path)

    retriever = vectordb.as_retriever(
        search_kwargs={"k": 4}
    )

    llm = load_llm()

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True
    )

    # -------------------------
    # CHAT MEMORY
    # -------------------------

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask a question about the document...")

    if question:

        st.session_state.messages.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.spinner("🔎 Searching knowledge base..."):

            result = qa_chain.invoke({"query": question})

            answer = result["result"]
            sources = result["source_documents"]

        with st.chat_message("assistant"):

            st.markdown(answer)

            with st.expander("📄 Source Context"):

                for doc in sources:
                    page = doc.metadata.get("page", "Unknown")

                    st.markdown(f"**Page {page}**")
                    st.write(doc.page_content[:400])
                    st.write("---")

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

else:
    st.info("👈 Upload a PDF to start chatting.")