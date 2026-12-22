
from src.document_loader import load_pdf
from src.text_splitter import split_documents
from src.embeddings import create_embeddings
from src.vector_store import create_vector_store
from src.retriever import get_relevant_documents
from src.llm import create_llm
from src.answer_generator import generate_answer


def create_rag_pipeline(pdf_path):

    # Load PDF
    documents = load_pdf(pdf_path)

    # Split documents into chunks
    chunks = split_documents(documents)

    # Create embeddings
    embeddings = create_embeddings()

    # Create FAISS vector database
    vector_store = create_vector_store(chunks, embeddings)

    # Create AI language model
    llm = create_llm()

    return vector_store, llm


def ask_question(vector_store, llm, question):
    relevant_documents = get_relevant_documents(
        vector_store, question
    )

    answer = generate_answer(
        llm, question, relevant_documents
    )

    return answer, relevant_documents
