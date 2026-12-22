
import streamlit as st
import tempfile
import os

from src.rag_pipeline import create_rag_pipeline, ask_question


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Customer Support Assistant",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>
.main {
    background-color: #f8f9fc;
}

.stButton button {
    border-radius: 8px;
    font-weight: 600;
}

[data-testid="stSidebar"] {
    background-color: #eef2f8;
}

.chat-heading {
    font-size: 18px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------
# SESSION STATE
# --------------------------------

if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "llm" not in st.session_state:
    st.session_state.llm = None

if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_name" not in st.session_state:
    st.session_state.document_name = None


# --------------------------------
# MAIN HEADING
# --------------------------------

st.title("🤖 AI Customer Support Assistant")

st.markdown("""
Welcome to your AI-powered customer support assistant!

Upload your PDF document and ask questions.
The chatbot will find relevant information and
provide answers based on your document.
""")

st.divider()


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.header("📄 Document Upload")

    st.write(
        "Upload your customer support PDF here."
    )

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if uploaded_file is not None:

        st.caption(
            f"Selected file: {uploaded_file.name}"
        )

        if st.button(
            "⚙️ Process PDF",
            use_container_width=True
        ):

            temp_path = None

            with st.spinner(
                "Processing your document..."
            ):

                try:

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as temp_file:

                        temp_file.write(
                            uploaded_file.getvalue()
                        )

                        temp_path = temp_file.name

                    vector_store, llm = create_rag_pipeline(
                        temp_path
                    )

                    st.session_state.vector_store = vector_store
                    st.session_state.llm = llm
                    st.session_state.messages = []
                    st.session_state.document_name = uploaded_file.name

                    st.success(
                        "PDF processed successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"Error processing PDF: {e}"
                    )

                finally:

                    if (
                        temp_path
                        and os.path.exists(temp_path)
                    ):
                        os.remove(temp_path)

    st.divider()

    st.subheader("📌 Instructions")

    st.write("""
    1. Upload a PDF document.
    2. Click Process PDF.
    3. Ask questions in the chat.
    4. Get answers from your document.
    """)

    st.divider()

    if st.session_state.vector_store is not None:

        st.success("Document is ready!")

        st.caption(
            f"Current document: {st.session_state.document_name}"
        )

    else:

        st.info("Please upload and process a PDF first.")


# --------------------------------
# CHAT SECTION
# --------------------------------

st.subheader("💬 Chat with Your Document")

if st.session_state.vector_store is not None:

    st.caption(
        "Ask any question related to your uploaded document."
    )

else:

    st.info(
        "👈 Upload and process a PDF using the sidebar to start chatting."
    )


# --------------------------------
# CLEAR CHAT
# --------------------------------

col1, col2 = st.columns([1, 5])

with col1:

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []
        st.rerun()


# --------------------------------
# DOWNLOAD CHAT HISTORY
# --------------------------------

if st.session_state.messages:

    chat_history = ""

    for message in st.session_state.messages:

        role = message["role"].upper()
        content = message["content"]

        chat_history += (
            f"{role}:\n{content}\n\n"
        )

    with col2:

        st.download_button(
            label="📥 Download Chat History",
            data=chat_history,
            file_name="chat_history.txt",
            mime="text/plain"
        )


# --------------------------------
# DISPLAY PREVIOUS MESSAGES
# --------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        if message["role"] == "assistant":

            sources = message.get("sources", [])

            if sources:

                with st.expander("📚 Source References"):

                    for index, source in enumerate(
                        sources,
                        start=1
                    ):

                        st.markdown(
                            f"**Source {index} - PDF Page {source['page']}**"
                        )

                        st.write(source["content"])

                        st.divider()


# --------------------------------
# ASK QUESTION
# --------------------------------

question = st.chat_input(
    "Ask your question here..."
)


if question:

    if st.session_state.vector_store is None:

        st.warning(
            "Please upload and process a PDF first."
        )

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner(
                "Finding the answer..."
            ):

                try:

                    answer, relevant_documents = ask_question(
                        st.session_state.vector_store,
                        st.session_state.llm,
                        question
                    )

                    st.write(answer)

                    sources = []

                    for document in relevant_documents:

                        page_number = (
                            document.metadata.get("page", 0) + 1
                        )

                        sources.append({
                            "page": page_number,
                            "content": document.page_content
                        })

                    if sources:

                        with st.expander(
                            "📚 Source References"
                        ):

                            for index, source in enumerate(
                                sources,
                                start=1
                            ):

                                st.markdown(
                                    f"**Source {index} - PDF Page {source['page']}**"
                                )

                                st.write(source["content"])

                                st.divider()

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as e:

                    st.error(
                        f"Error generating answer: {e}"
                    )
