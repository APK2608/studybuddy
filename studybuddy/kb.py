import os

os.environ["OMP_NUM_THREADS"] = "2"
os.environ["MKL_NUM_THREADS"] = "2"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

import torch

torch.set_num_threads(2)

from pathlib import Path
from functools import lru_cache

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from studybuddy.loaders import load_all


# Knowledge base configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIRECTORY = PROJECT_ROOT / "data"
PERSIST_DIRECTORY = PROJECT_ROOT / "chroma_db"

COLLECTION_NAME = "studybuddy"


# Day 09: Document chunking
def split_docs(
    docs,
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP
):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    return splitter.split_documents(docs)


# Day 09: Local embeddings
@lru_cache(maxsize=1)
def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={
            "normalize_embeddings": True,
            "batch_size": 8
        }
    )


# Day 10: Build or load the persistent vector index
def build_index(
    data_dir=DATA_DIRECTORY,
    persist_directory=PERSIST_DIRECTORY
):
    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=str(persist_directory),
        collection_metadata={"hnsw:space": "cosine"}
    )

    # Check whether the collection already contains documents
    existing_docs = store.get(limit=1)

    if existing_docs["ids"]:
        print("Existing vector index loaded successfully.")
        print("Skipping document embedding to avoid duplicates.")
        return store

    print("Vector store is empty.")
    print("Loading documents...")

    docs = load_all(str(data_dir))

    if not docs:
        raise ValueError(
            "No documents found in the data directory."
        )

    print(f"Original documents/pages: {len(docs)}")

    chunks = split_docs(docs)

    if not chunks:
        raise ValueError("No document chunks generated.")

    print(f"Total chunks generated: {len(chunks)}")
    print("Generating embeddings and storing chunks...")

    store.add_documents(chunks)

    print("Vector index created successfully.")
    print(f"Saved to: {persist_directory}")

    return store


# Day 10: Create a retriever
def get_retriever(k=4, search_type="similarity", store=None):
    if k < 1:
        raise ValueError("k must be at least 1.")

    if search_type not in ["similarity", "mmr"]:
        raise ValueError(
            "search_type must be 'similarity' or 'mmr'."
        )

    if store is None:
        store = build_index()

    search_kwargs = {"k": k}

    if search_type == "mmr":
        search_kwargs.update({
            "fetch_k": max(20, k * 4),
            "lambda_mult": 0.5
        })

    return store.as_retriever(
        search_type=search_type,
        search_kwargs=search_kwargs
    )
