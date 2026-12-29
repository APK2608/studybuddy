
import itertools
import numpy as np

from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings


# --------------------------------
# PART 1: DOCUMENT CHUNKING
# --------------------------------

print("\n========== DOCUMENT CHUNKING ==========")

documents = load_all("data")

if not documents:
    raise ValueError("No PDF or TXT documents found in data/.")

print("Original documents/pages:", len(documents))

# Compare three chunk sizes.
# Use 20% overlap for each configuration.
for size in [300, 1000, 2000]:

    overlap = int(size * 0.20)

    chunks = split_docs(
        documents,
        chunk_size=size,
        chunk_overlap=overlap
    )

    print(f"\nChunk size: {size}")
    print(f"Chunk overlap: {overlap}")
    print(f"Total chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks[:3], start=1):
        print(f"\nChunk {index}:")
        print(chunk.page_content[:200])

        print(
            "Ends with sentence punctuation:",
            chunk.page_content.rstrip().endswith((".", "!", "?"))
        )


# --------------------------------
# PART 2: EMBEDDINGS
# --------------------------------

print("\n========== EMBEDDINGS ==========")

sentences = [
    "Artificial intelligence enables machines to perform intelligent tasks.",
    "Machine learning allows computers to learn from data.",
    "Deep learning uses neural networks to identify complex patterns.",
    "The government has announced new tax filing deadlines.",
    "Football players train regularly before important matches.",
    "Cooking requires ingredients, preparation and proper techniques."
]

embeddings_model = get_embeddings()

vectors = embeddings_model.embed_documents(sentences)


# --------------------------------
# PART 3: COSINE SIMILARITY
# --------------------------------

def cosine_similarity(vector_a, vector_b):

    return np.dot(vector_a, vector_b) / (
        np.linalg.norm(vector_a) * np.linalg.norm(vector_b)
    )


print("\n========== SIMILARITY SCORES ==========")

for i, j in itertools.combinations(range(len(sentences)), 2):

    score = cosine_similarity(vectors[i], vectors[j])

    print(f"\nSentence {i + 1}: {sentences[i]}")
    print(f"Sentence {j + 1}: {sentences[j]}")
    print(f"Cosine similarity: {score:.4f}")


print("\nDay 09 practice completed!")
