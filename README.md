# 🤖 Domain Specific RAG Chatbot (Machine Learning)

This project implements a **Retrieval-Augmented Generation (RAG) chatbot** that answers questions using a Machine Learning knowledge base PDF.

The system retrieves relevant information from the document and uses a **locally running Large Language Model (Mistral-7B)** to generate accurate responses.

---

# 📌 Features

- Retrieval-Augmented Generation (RAG)
- Local LLM inference using **Mistral-7B via Ollama**
- FAISS vector database
- BGE embeddings for semantic search
- Source citations from the document
- Interactive Streamlit chat interface

---

# 🧠 Technologies Used

- Python
- LangChain
- FAISS Vector Database
- Sentence Transformers
- Streamlit
- Ollama
- Mistral-7B LLM

---

# ⚙️ System Architecture

```
PDF → Text Splitting → Embeddings → FAISS Vector DB → Retriever → Mistral LLM → Answer
```

Detailed architecture:

```
PDF Knowledge Base
      ↓
Document Loader (PyPDFLoader)
      ↓
Text Chunking (RecursiveCharacterTextSplitter)
      ↓
Embeddings (BAAI/bge-small-en)
      ↓
Vector Store (FAISS)
      ↓
Retriever
      ↓
Local LLM (Mistral-7B via Ollama)
      ↓
Generated Response
```

---

# 📂 Project Structure

```
domain-chatbot-rag
│
├── app.py
├── requirements.txt
├── README.md
├── setup_project.bat
├── run_project.bat
│
└── data
    └── knowledge.pdf
```

---

# 🚀 Setup Instructions

### 1 Install Python Dependencies

Run:

```
pip install -r requirements.txt
```

---

### 2 Install Ollama

Download from:

https://ollama.com/download

---

### 3 Download Mistral Model

```
ollama pull mistral

ollama run mistral  #run on powershell after download of LLM ollam on your system and ask anything to check if it is working or not
```

---

### 4 Run the Application

```
streamlit run app.py
```

Open:

```
http://localhost:8501
```

---

or


run first -> setup_project.bat 
then 2nd->  run_project.bat

# 💬 Example Questions

### Q1
**What is machine learning?**

Answer:  
Machine Learning is a branch of artificial intelligence that enables systems to learn patterns from data and make predictions without explicit programming.

---

### Q2
**What is supervised learning?**

Answer:  
Supervised learning is a machine learning technique where models are trained using labeled datasets to learn the mapping between inputs and outputs.

---

### Q3
**Explain linear regression**

Answer:  
Linear regression is a statistical method used to model the relationship between a dependent variable and one or more independent variables.

---

# 🎓 Project Objective

The objective of this project is to build a **domain-specific chatbot using Retrieval-Augmented Generation (RAG)** that combines:

- document retrieval
- semantic search
- large language model reasoning

This approach improves answer accuracy by grounding responses in the provided knowledge base.

---

# 👨‍💻 Author

Debojit Mishra

Course Project – AI Chatbot using LangChain