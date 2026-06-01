from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# ==== Configuration ====
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
PERSIST_DIR = "chroma_db"
TOP_K_RESULTS = 3   # Number of relevant chunks to retrieve

# ==== Load the embedding model (must match the one used during DB creation) ====
embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

# ==== Load the persisted Chroma vector database ====
vectordb = Chroma(
    persist_directory=PERSIST_DIR,
    embedding_function=embedding_model
)

# ==== Create a retriever ====
retriever = vectordb.as_retriever(search_kwargs={"k": TOP_K_RESULTS})

# ==== Function to retrieve evidence for a given query ====
def retrieve_evidence(query: str) -> str:
    """
    Retrieve relevant document chunks from the knowledge base.
    
    Args:
        query: User's question or clinical context (e.g., "diabetes lifestyle recommendations")
    
    Returns:
        Concatenated text of the top-k relevant chunks.
    """
    docs = retriever.invoke(query)
    # Join the page_content of each retrieved document with double newlines
    return "\n\n".join([doc.page_content for doc in docs])