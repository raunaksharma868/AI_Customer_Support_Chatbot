
# 🤖 AI Customer Support Chatbot with RAG

An AI-powered customer support chatbot that answers user questions based on uploaded PDF documents using Retrieval-Augmented Generation (RAG).

## 📌 Project Overview

This project allows users to upload customer support PDF documents and ask questions in natural language. The chatbot retrieves relevant information from the document and generates accurate answers using an AI language model.


## 🌐 Live Demo

Try the chatbot online:

[Open AI Customer Support Chatbot]
https://aicustomersupportchatbot-k9okz3szhffaetzwnumak6.streamlit.app/


## ✨ Features

- PDF document upload
- Automatic text extraction
- Text chunking
- Semantic search
- AI-powered question answering
- Source references with PDF page numbers
- Chat history
- Download chat history
- Clear chat option
- Answers based on document context

## 🛠️ Technologies Used

- Python
- Streamlit
- LangChain
- Groq API
- Hugging Face Embeddings
- Sentence Transformers
- FAISS Vector Database
- PyPDF

## ⚙️ How It Works

1. User uploads a PDF document.
2. Text is extracted from the PDF.
3. Extracted text is divided into smaller chunks.
4. Hugging Face converts chunks into numerical embeddings.
5. FAISS stores the embeddings for similarity search.
6. User asks a question.
7. Retriever finds the most relevant chunks.
8. Groq LLM generates an answer using the retrieved context.
9. The chatbot displays the answer and source references.

## 🧠 RAG Architecture

PDF Upload → Text Extraction → Text Splitting → Embeddings → FAISS Vector Store → Retriever → Groq LLM → Answer Generation

## 📂 Project Structure

```text
AI_Customer_Support_Chatbot/
│
├── assets/
├── data/
├── src/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm.py
│   ├── answer_generator.py
│   └── rag_pipeline.py
│
├── vectorstore/
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd AI_Customer_Support_Chatbot
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project root directory.

Add:

```text
GROQ_API_KEY=your_groq_api_key
```

### 7. Run the application

```bash
python -m streamlit run main.py
```

## 🔐 Security

Keep your API key private. Never upload your `.env` file to GitHub.

## 🎯 Project Objective

The main objective is to provide an intelligent document-based customer support system that retrieves relevant information and answers customer queries efficiently.

## 👩‍💻 Developed With

Python, LangChain, Streamlit, Hugging Face, FAISS and Groq.
