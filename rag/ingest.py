import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# ==== Configuration ====
PDF_FOLDER = knowledge          # Folder containing your PDF files
CHUNK_SIZE = 1000                 # Size of each text chunk
CHUNK_OVERLAP = 200               # Overlap between chunks
EMBEDDING_MODEL = all-MiniLM-L6-v2
PERSIST_DIR = chroma_db         # Where Chroma will store the database

# ==== 1) Load all PDFs from the folder ====
if not os.path.exists(PDF_FOLDER)
    raise FileNotFoundError(fFolder '{PDF_FOLDER}' does not exist. Please create it and add PDF files.)

documents = []
for file in os.listdir(PDF_FOLDER)
    if file.lower().endswith(.pdf)
        pdf_path = os.path.join(PDF_FOLDER, file)
        print(fLoading {file})
        loader = PyPDFLoader(pdf_path)
        documents.extend(loader.load())

if not documents
    raise ValueError(fNo PDF files found in folder '{PDF_FOLDER}'.)

print(fLoaded {len(documents)} document pages.)

# ==== 2) Split documents into chunks ====
splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=[nn, n,  , ]   # Good defaults for natural language
)
docs = splitter.split_documents(documents)
print(fSplit into {len(docs)} chunks.)

# ==== 3) Create embeddings and build Chroma vector store ====
print(Loading embedding model (this may take a moment the first time)...)
embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

print(Creating Chroma vector database...)
vectordb = Chroma.from_documents(
    documents=docs,
    embedding=embedding_model,
    persist_directory=PERSIST_DIR
)

# Persist to disk (Chroma does this automatically with persist_directory)
print(fChromaDB successfully created and persisted to '{PERSIST_DIR}'.)
print(fYou can now query it with vectordb.similarity_search('your query'))