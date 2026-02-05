import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

# 1. Load  API Key
load_dotenv()


def build_knowledge_base():
    # Path where PDFs are stored
    doc_path = "docs/"

    print("📂 Loading documents from /docs...")
    all_docs = []

    # Loop through every file in the docs folder
    for file in os.listdir(doc_path):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(doc_path, file))
            all_docs.extend(loader.load())

    # 2. Split the text into manageable "Chunks"
    #  helps the AI find specific answers faster
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = text_splitter.split_documents(all_docs)
    print(f"✂️ Split manuals into {len(chunks)} searchable chunks.")

    # 3. Vector Database (The "Brain")
    print("🧠 Creating Vector Database (ChromaDB)...")
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=OpenAIEmbeddings(),
        persist_directory="./chroma_db"  # saves the brain to computer
    )

    print("✅ Success! Your IT Knowledge Base is ready.")


if __name__ == "__main__":
    build_knowledge_base()