
from pathlib import Path

from studybuddy.kb import build_index, get_retriever


# Build or load the persistent vector store
print("\n========== BUILDING VECTOR INDEX ==========\n")

store = build_index()

total_chunks = len(store.get()["ids"])

print(f"Total stored chunks: {total_chunks}")


# Helper function to display retrieved documents
def print_results(results, preview_length=500):

    for i, doc in enumerate(results, start=1):

        source = doc.metadata.get("source", "Unknown")

        raw_page = doc.metadata.get("page")

        # PyPDFLoader generally uses zero-based page numbers
        if isinstance(raw_page, int):
            page = raw_page + 1
        else:
            page = "N/A"

        print(f"\nResult {i}")
        print(f"Source file: {Path(str(source)).name}")
        print(f"Full source: {source}")
        print(f"PDF page: {page}")
        print(f"Raw page metadata: {raw_page}")

        print("\nRetrieved content:")
        print(doc.page_content[:preview_length])

        print("-" * 60)


# Experiment 1: Five semantic search questions
print("\n========== SEMANTIC SEARCH CHALLENGE ==========\n")

questions = [
    "What is artificial intelligence?",

    "How did artificial intelligence originate "
    "and develop over time?",

    "What is the difference between artificial "
    "intelligence and machine learning?",

    "How can artificial intelligence be used "
    "in the travel and tourism industry?",

    "What are the risks and challenges of "
    "using artificial intelligence?"
]

verification_results = []

for i, question in enumerate(questions, start=1):

    print(f"\n{'=' * 60}")
    print(f"QUESTION {i}: {question}")
    print("=" * 60)

    results = store.similarity_search(
        question,
        k=3
    )

    print_results(results, preview_length=1000)

    while True:

        verdict = input(
            "\nDid at least one result contain "
            "the correct passage? (y/n): "
        ).strip().lower()

        if verdict in ["y", "n"]:
            break

        print("Please enter y or n.")

    verification_results.append({
        "question": question,
        "correct": verdict == "y"
    })


# Experiment 1: Verification summary
print("\n========== VERIFICATION SUMMARY ==========\n")

correct_count = 0

for i, result in enumerate(
    verification_results,
    start=1
):

    status = "Correct" if result["correct"] else "Incorrect"

    if result["correct"]:
        correct_count += 1

    print(f"Question {i}: {result['question']}")
    print(f"Result: {status}\n")

print(f"Correct retrievals: {correct_count}/5")
print(f"Success rate: {correct_count / 5 * 100:.1f}%")

if correct_count >= 4:
    print("Semantic search challenge completed!")
else:
    print("Retrieval quality needs improvement.")


# Experiment 2: Compare k=2 and k=6
print("\n========== K VALUE COMPARISON ==========\n")

test_question = (
    "How can artificial intelligence be used "
    "in the travel and tourism industry?"
)

print(f"Question: {test_question}")

for k in [2, 6]:

    print(f"\n========== k = {k} ==========")

    retriever = get_retriever(
        k=k,
        search_type="similarity",
        store=store
    )

    results = retriever.invoke(test_question)

    print(f"Total retrieved chunks: {len(results)}")

    print_results(results)


# Experiment 3: Similarity search vs MMR
print("\n========== SEARCH TYPE COMPARISON ==========\n")

for search_type in ["similarity", "mmr"]:

    print(f"\nSearch type: {search_type.upper()}")

    retriever = get_retriever(
        k=4,
        search_type=search_type,
        store=store
    )

    results = retriever.invoke(test_question)

    print(f"Total retrieved chunks: {len(results)}")

    print_results(results)


print("\n========== DAY 10 COMPLETED ==========\n")

print("Vector indexing completed.")
print("Semantic search tested.")
print("K value comparison completed.")
print("Similarity search and MMR tested.")
print(f"Manual verification: {correct_count}/5")