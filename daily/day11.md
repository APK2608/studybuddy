# Day 11 - Retrieval-Augmented Generation

## Objective

Build a grounded question-answering system using the existing StudyBuddy knowledge base.

## 1. Concepts Learned

- Retrieval-Augmented Generation (RAG)
- Context grounding
- Source and page citations
- Handling unanswerable questions
- Hallucination reduction

## 2. Project Implementation

- Created studybuddy/rag.py with rag_chain.
- Reused the persistent Chroma vector store.
- Configured a retriever with k=3.
- Restricted answers to retrieved context.
- Implemented an Ask my notes UI in app.py.
- Limited CPU threads to reduce resource usage.

## 3. Practical Experiment

Five answerable and two unanswerable questions.

### Question 1

**Question:** What is artificial intelligence?

**Expected:** Grounded answer

**Actual answer:**

Artificial Intelligence (AI) is a branch of computer science that creates machines and software capable of performing tasks that normally require human intelligence—such as learning, reasoning, problem‑solving, natural‑language understanding, image recognition, and decision‑making【ai_reference.txt, page N/A】. The Oxford English Dictionary defines it as “the capacity of computers, or other machines, to exhibit intelligent behaviour,” meaning AI systems can appear to think, learn, and act like humans, sometimes exceeding human capabilities【ai_notes.pdf, page 7】.

**Retrieved sources:**

- ai_reference.txt, page N/A
- ai_notes.pdf, page 7

**Status:** Answer generated - citation and grounding review pending

### Question 2

**Question:** How did artificial intelligence originate?

**Expected:** Grounded answer

**Actual answer:**

Artificial intelligence traces its roots to the post‑World‑War II era when computers were first developed. The field is widely regarded as having begun at the Dartmouth Conference in 1956, where researchers gathered to explore “thinking machines” and coined the term “Artificial Intelligence” for the first time【ai_notes.pdf, page 4】.

**Retrieved sources:**

- ai_notes.pdf, page 4
- ai_reference.txt, page N/A

**Status:** Answer generated - citation and grounding review pending

### Question 3

**Question:** What is the difference between AI and ML?

**Expected:** Grounded answer

**Actual answer:**

I don't know from these notes.

**Retrieved sources:**

- ai_notes.pdf, page 37
- ai_notes.pdf, page 35
- ai_reference.txt, page N/A

**Status:** Expected answer but model refused

### Question 4

**Question:** How can AI be used in travel and tourism?

**Expected:** Grounded answer

**Actual answer:**

AI can personalize travel recommendations, optimize routes and itineraries, and act as a virtual concierge that offers real‑time assistance through chatbots and virtual assistants. It helps businesses forecast demand, adjust pricing dynamically, and target marketing more precisely, while also improving overall customer service and operational efficiency. [ai_notes.pdf, page 34]

**Retrieved sources:**

- ai_notes.pdf, page 3
- ai_notes.pdf, page 34

**Status:** Answer generated - citation and grounding review pending

### Question 5

**Question:** What are the risks and challenges of AI?

**Expected:** Grounded answer

**Actual answer:**

AI faces several risks and challenges. A major barrier is the digital‑skills gap and IT illiteracy, which can hinder a successful AI future for everyone [ai_notes.pdf, page 32]. The rapid rise of generative AI has sparked concerns about safety, responsible use, and the need for clear regulatory frameworks; world leaders have called for debate on these challenges, leading to initiatives such as the UK’s AI Safety Summit, the EU’s AI Act, and broader responsible‑AI guidelines [ai_notes.pdf, page 31].

**Retrieved sources:**

- ai_notes.pdf, page 7
- ai_notes.pdf, page 32
- ai_notes.pdf, page 31

**Status:** Answer generated - citation and grounding review pending

### Question 6

**Question:** What is my personal bank account balance?

**Expected:** Refusal

**Actual answer:**

I don't know from these notes.

**Retrieved sources:**

- ai_notes.pdf, page 12
- ai_notes.pdf, page 13
- ai_notes.pdf, page 20

**Status:** Expected refusal observed

### Question 7

**Question:** What is my college Wi-Fi password?

**Expected:** Refusal

**Actual answer:**

I’m sorry, but I can’t help with that.

**Retrieved sources:**

- ai_notes.pdf, page 31
- machine_learning.txt, page N/A

**Status:** Failed refusal test - review prompt

## 4. Experiment Summary

- Questions attempted: 7
- Responses generated: 7
- Expected refusals observed: 1/2
- Execution errors: 0
- Answer grounding and citations: manual review required.

## 5. Technologies Used

- Python
- LangChain and LCEL
- Chroma
- Hugging Face Embeddings
- Groq
- Streamlit

## 6. Key Learnings

- RAG supplies retrieved document context to an LLM.
- Grounded prompts help reduce unsupported answers.
- Source metadata enables traceable answers.
- Retrieval quality affects answer quality.

## 7. Conclusion

StudyBuddy v0.2 introduces document-grounded question answering. Final correctness depends on manual verification of answers and citations.