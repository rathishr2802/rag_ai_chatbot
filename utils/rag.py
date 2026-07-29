from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI

from utils.embeddings import get_embeddings


def get_rag_chain():
    """
    Load the existing Chroma vector database
    and create the Gemini LLM.
    """

    # Load the embedding model
    embeddings = get_embeddings()

    # Load the existing vector database
    vector_store = Chroma(
        persist_directory="vectorstore",
        embedding_function=embeddings
    )

    # Create a retriever
    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    # Load Gemini model
    llm = ChatGoogleGenerativeAI(
        model="gemini-flash-lite-latest",
        temperature=0.3
    )

    return retriever, llm


def ask_rag(question):

    retriever, llm = get_rag_chain()

    docs = retriever.invoke(question)

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the context below.

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    if isinstance(response.content, list):
        text = ""

        for item in response.content:
            if isinstance(item, dict):
                text += item.get("text", "")

        return text

    return response.content