from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    TextLoader
)

# 1. Load PDF
pdf_pages = PyPDFLoader(
    "data/ai_notes.pdf"
).load()

# 2. Load website
web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Large_language_model"
).load()

# 3. Load text file
text_docs = TextLoader(
    "data/machine_learning.txt",
    encoding="utf-8"
).load()

# 4. Print document counts
print("\n--- DOCUMENT COUNTS ---")

print("PDF documents:", len(pdf_pages))
print("Web documents:", len(web_docs))
print("Text documents:", len(text_docs))

# 5. Print metadata
print("\n--- PDF METADATA ---")

for doc in pdf_pages:
    print(doc.metadata)

print("\n--- WEB METADATA ---")

for doc in web_docs:
    print(doc.metadata)

print("\n--- TEXT METADATA ---")

for doc in text_docs:
    print(doc.metadata)