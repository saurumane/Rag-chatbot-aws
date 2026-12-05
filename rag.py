
import os
from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import CharacterTextSplitter
import os

from langchain_chroma import Chroma
from langchain_community.document_loaders import TextLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import CharacterTextSplitter


from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma   # or: from langchain_community.vectorstores import Chroma

# Runs once, when the app starts
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

db = Chroma(
    persist_directory="chroma_db",
    collection_name="policy_clean",
    embedding_function=embeddings,
)


# Runs for every question
def search_documents(question, k=3):
    results = db.similarity_search(question, k=k)
    return [doc.page_content for doc in results]