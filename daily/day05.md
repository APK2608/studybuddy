
# Day 05 – Structured Output: Flashcards and Quizzes

**Date:** 25 December 2026

## 1. Objective

Learn how to generate structured AI responses using Pydantic schemas and LangChain's structured output capabilities.

## 2. Concepts Learned

- Structured output in LLMs
- Pydantic BaseModel
- Field descriptions
- with_structured_output()
- Data validation
- Generating flashcards and quizzes
- Converting unstructured AI responses into structured data

## 3. Development Environment

- Python virtual environment: .venv
- LLM Provider: Groq Cloud
- Framework: LangChain
- Data validation: Pydantic 2.14.4
- Execution: Python

Used cloud-based inference to avoid additional hardware and storage requirements.

## 4. Project Implementation

Created:

studybuddy/schemas.py

Implemented four Pydantic models:

### A. Flashcard

Fields:
- question
- answer

### B. FlashcardSet

Fields:
- topic
- cards

### C. QuizQuestion

Fields:
- question
- options
- correct_answer
- explanation

### D. QuizSet

Fields:
- topic
- questions

## 5. Experiments and Results

### Experiment 1 – Flashcard Generation

Topic: Large Language Models

Generated 5 beginner-level flashcards.

Results:

1. Definition of Large Language Models.
2. Next-token prediction.
3. Importance of training datasets.
4. In-context learning.
5. Common LLM architectures.

Observation:

Successfully generated five structured flashcards with questions and concise answers.

### Experiment 2 – Quiz Generation

Topic: Generative AI

Generated 3 multiple-choice questions.

Topics covered:

1. Definition of Generative AI.
2. GPT and text generation.
3. Latent space in image generation.

Each question contained:
- Four answer options.
- One correct answer.
- A short explanation.

Observation:

Successfully generated structured quiz questions with answer options and explanations.

## 6. Validation

Used Pydantic structured output to generate data in the required format.

Implemented validation checks:

- Exactly 5 flashcards generated.
- Exactly 3 quiz questions generated.
- Every quiz question contains 4 options.
- Correct answer must match one of the available options.

All validation assertions passed successfully.

## 7. Key Learnings

- Understood structured output in LLM applications.
- Learned to define schemas using Pydantic.
- Used with_structured_output() with LangChain.
- Generated flashcards and quizzes in structured formats.
- Learned how schema validation improves output reliability.
- Understood how structured data can be reused in applications.

## 8. Project Files Added

studybuddy/schemas.py
day05_experiment.py
daily/day05.md

## 9. Conclusion

Successfully implemented structured flashcard and quiz generation for StudyBuddy using LangChain, Groq and Pydantic.

The application can now generate educational flashcards and multiple-choice quizzes with validated fields instead of returning only plain-text responses.

This is another important step towards building a complete AI-powered learning assistant.

## 10. Resources

- https://docs.langchain.com/
- https://docs.pydantic.dev/
- https://python.langchain.com/
