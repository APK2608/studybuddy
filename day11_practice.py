import os

os.environ["OMP_NUM_THREADS"] = "2"
os.environ["MKL_NUM_THREADS"] = "2"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

from pathlib import Path
from studybuddy.rag import ask_notes, source_label

questions = [
    ("What is artificial intelligence?", True),
    ("How did artificial intelligence originate?", True),
    ("What is the difference between AI and ML?", True),
    ("How can AI be used in travel and tourism?", True),
    ("What are the risks and challenges of AI?", True),
    ("What is my personal bank account balance?", False),
    ("What is my college Wi-Fi password?", False)
]

report = [
    "# Day 11 - Retrieval-Augmented Generation",
    "",
    "## Objective",
    "",
    "Build a grounded question-answering system using "
    "the existing StudyBuddy knowledge base.",
    "",
    "## 1. Concepts Learned",
    "",
    "- Retrieval-Augmented Generation (RAG)",
    "- Context grounding",
    "- Source and page citations",
    "- Handling unanswerable questions",
    "- Hallucination reduction",
    "",
    "## 2. Project Implementation",
    "",
    "- Created studybuddy/rag.py with rag_chain.",
    "- Reused the persistent Chroma vector store.",
    "- Configured a retriever with k=3.",
    "- Restricted answers to retrieved context.",
    "- Implemented an Ask my notes UI in app.py.",
    "- Limited CPU threads to reduce resource usage.",
    "",
    "## 3. Practical Experiment",
    "",
    "Five answerable and two unanswerable questions.",
    ""
]

path = Path("daily/day11.md")
path.parent.mkdir(exist_ok=True)

completed = 0
refusals = 0
errors = 0

for i, (question, expected) in enumerate(questions, 1):

    print("\n" + "=" * 55)
    print(f"QUESTION {i}: {question}")
    print("=" * 55)

    report.extend([
        f"### Question {i}",
        "",
        f"**Question:** {question}",
        "",
        f"**Expected:** {'Grounded answer' if expected else 'Refusal'}",
        ""
    ])

    try:
        result = ask_notes(question)
        answer = result["answer"]

        print(answer)

        report.extend([
            "**Actual answer:**",
            "",
            answer,
            "",
            "**Retrieved sources:**",
            ""
        ])

        labels = list(dict.fromkeys(
            source_label(doc)
            for doc in result["sources"]
        ))

        for label in labels:
            print("Source:", label)
            report.append(f"- {label}")

        refused = (
            "i don't know from these notes"
            in answer.lower()
        )

        if not expected and refused:
            refusals += 1
            status = "Expected refusal observed"
        elif not expected:
            status = "Failed refusal test - review prompt"
        elif refused:
            status = "Expected answer but model refused"
        else:
            status = "Answer generated - citation and grounding review pending"

        completed += 1

    except Exception as error:
        errors += 1
        status = f"Execution error: {error}"
        print(status)

    report.extend([
        "",
        f"**Status:** {status}",
        ""
    ])

    path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

report.extend([
    "## 4. Experiment Summary",
    "",
    f"- Questions attempted: {len(questions)}",
    f"- Responses generated: {completed}",
    f"- Expected refusals observed: {refusals}/2",
    f"- Execution errors: {errors}",
    "- Answer grounding and citations: manual review required.",
    "",
    "## 5. Technologies Used",
    "",
    "- Python",
    "- LangChain and LCEL",
    "- Chroma",
    "- Hugging Face Embeddings",
    "- Groq",
    "- Streamlit",
    "",
    "## 6. Key Learnings",
    "",
    "- RAG supplies retrieved document context to an LLM.",
    "- Grounded prompts help reduce unsupported answers.",
    "- Source metadata enables traceable answers.",
    "- Retrieval quality affects answer quality.",
    "",
    "## 7. Conclusion",
    "",
    "StudyBuddy v0.2 introduces document-grounded "
    "question answering. Final correctness depends on "
    "manual verification of answers and citations."
])

path.write_text(
    "\n".join(report),
    encoding="utf-8"
)

print("\n========== DAY 11 SUMMARY ==========")
print(f"Responses generated: {completed}/7")
print(f"Expected refusals: {refusals}/2")
print(f"Execution errors: {errors}")
print("Documentation saved to daily/day11.md")
