
def get_relevant_documents(vector_store, question):

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    relevant_documents = retriever.invoke(question)

    return relevant_documents
