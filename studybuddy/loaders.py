
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder="data"):
    """
    Load all PDF and TXT files from the given folder.

    Returns a list of LangChain Document objects.
    """

    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Data folder not found: {folder}"
        )

    documents = []

    # Load PDF files (one Document per page)
    pdf_files = sorted(folder_path.glob("*.pdf"))

    for file_path in pdf_files:

        loader = PyPDFLoader(str(file_path))

        documents.extend(loader.load())

    # Load TXT files (usually one Document per file)
    text_files = sorted(folder_path.glob("*.txt"))

    for file_path in text_files:

        loader = TextLoader(
            str(file_path),
            encoding="utf-8"
        )

        documents.extend(loader.load())

    return documents
