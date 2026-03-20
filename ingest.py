from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
import os

load_dotenv()

print("Starting PDF ingestion...")

# ✅ PDF path (make sure your PDF is inside data folder)
PDF_PATH = "data/Nidhi Tripathi AI Engineer.pdf"
if not os.path.exists(PDF_PATH):
    print("❌ PDF file not found at:", PDF_PATH)
    exit()

print("Reading PDF...")
loader = PyPDFLoader(PDF_PATH)
docs = loader.load()

print("Total pages:", len(docs))

print("Splitting text...")
splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
chunks = splitter.split_documents(docs)

print("Total chunks:", len(chunks))

print("Creating embeddings...")
embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")

print("Saving to vector database...")
db = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db"
)
db.persist()

print("✅ INGESTION COMPLETED SUCCESSFULLY")
