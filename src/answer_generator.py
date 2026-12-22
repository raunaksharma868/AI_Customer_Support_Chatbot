
def generate_answer(llm, question, relevant_documents):

    context = "\n\n".join(
        document.page_content
        for document in relevant_documents
    )

    prompt = f"""
    You are an AI Customer Support Assistant.

    Answer the user's question using only the
    information provided in the context.

    If the answer is not available in the context,
    clearly say that you do not have this information.

    Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    response = llm.invoke(prompt)

    return response.content
