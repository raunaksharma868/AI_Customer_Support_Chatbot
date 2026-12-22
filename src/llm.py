
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path
import streamlit as st
import os

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


def create_llm():

    api_key = os.getenv("GROQ_API_KEY")

    # Read API key from Streamlit Cloud secrets
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        pass

    if not api_key:
        raise ValueError("Groq API key not found.")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        api_key=api_key
    )

    return llm
