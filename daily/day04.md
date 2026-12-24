
# Day 04 – Prompt Templates, LCEL and AI Workflows

**Date:** 24 December 2026

## 1. Objective

Learn reusable prompt templates, LangChain Expression
Language (LCEL), output parsers, workflow architecture
and batch processing.

## 2. Concepts Learned

- Prompt templates with dynamic variables
- ChatPromptTemplate
- LangChain Expression Language (LCEL)
- Pipe operator (|)
- StrOutputParser
- Workflows vs AI agents
- Batch processing using .batch()

## 3. Development Environment

- Processor: Intel Core i3-10110U
- RAM: 8 GB
- Graphics: Intel UHD Graphics
- Available storage: Approximately 20 GB
- Python environment: .venv
- LLM Provider: Groq Cloud
- Model: GPT-OSS 20B

Used cloud inference to avoid additional hardware
and storage requirements for local LLM execution.

## 4. Project Implementation

Created:

studybuddy/chains.py

Implemented two reusable chains:

### A. Explain Chain

Created using ChatPromptTemplate.

Inputs:
- topic
- level

Supported educational levels:
- School
- College
- Professional

Output:
A detailed explanation of the requested topic,
adapted to the learner's educational level.

Tested with:

Topic: Embeddings
Level: College

### B. Study Chain

Created a two-step workflow using LCEL.

Workflow:
1. Receive the topic and educational level.
2. Generate an explanation using explain_chain.
3. Pass the explanation to the revision prompt.
4. Generate exactly three revision points.

Output:
Three concise revision points based on the generated
topic explanation.

## 5. LCEL Implementation

Used the following structure:

explain_prompt | llm | StrOutputParser()

For the complete study workflow:

explain_chain
| RunnableLambda
| revision_prompt
| llm
| StrOutputParser()

The pipe operator connects individual components
and allows the complete workflow to execute as one chain.

## 6. Experiments and Results

### Experiment 1 – Explain Chain

Topic: Embeddings

Level: College

Result:

Embeddings are numerical representations of words,
images or other data in a high-dimensional vector space.

Similar items are represented by nearby vectors,
allowing machine learning models to identify semantic
relationships and similarities.

Practical example:
Movie recommendation systems can use embeddings
to identify similarities between movies and recommend
related films to users.

Observation:

The explain_chain successfully generated a structured
explanation with a practical example.

### Experiment 2 – Study Chain

Topic: Machine Learning

Result:

- ML allows computers to learn patterns from data and
  use them to make predictions or decisions.
- Training uses examples, such as labelled emails,
  to identify patterns and recognize features.
- Main ML types include supervised learning,
  unsupervised learning and reinforcement learning.

Observation:

The study_chain successfully converted the generated
explanation into three concise revision points.

### Experiment 3 – Batch Processing

Used .batch() to process three different topics
through the same reusable workflow.

Topics:

1. Tokens
2. Temperature in LLMs
3. Context Window

#### Topic 1: Tokens

Generated revision points:

- Tokens are units used by systems to process text,
  code and other information.
- Programming languages use lexical analysis to
  identify tokens such as keywords and operators.
- NLP systems tokenize text into words or subwords,
  while authentication systems also use tokens such as JWT.

#### Topic 2: Temperature in LLMs

Generated revision points:

- Temperature controls the randomness of token selection
  by modifying the probability distribution.
- Low temperature produces more predictable and consistent
  responses.
- High temperature encourages more diverse and creative
  responses but can increase the likelihood of errors.

#### Topic 3: Context Window

Generated revision points:

- The context window represents the amount of information
  an LLM can process within a single context.
- Larger context windows allow models to process longer
  conversations and documents.
- Long documents can be divided into chunks or summarized
  when they exceed the model's context limit.

Observation:

Successfully processed all three topics using batch()
without manually invoking the chain separately for
each topic.

## 7. Workflow vs AI Agent

A workflow follows predefined steps designed by
the developer, whereas an AI agent can dynamically
decide which steps and tools to use to achieve a goal.

Example:

Workflow:
Explain a topic → Generate revision points.

AI Agent:
Understand the student's request → Decide whether
to explain, search study materials or generate a quiz.

## 8. Key Learnings

- Learned to create reusable prompt templates.
- Understood dynamic variables in ChatPromptTemplate.
- Explored LCEL and the pipe operator.
- Used StrOutputParser to extract plain text.
- Built a two-step AI workflow.
- Learned to connect multiple chains.
- Implemented batch processing using .batch().
- Understood the difference between workflows
  and autonomous AI agents.

## 9. Project Files Added

studybuddy/chains.py
day04_experiment.py
daily/day04.md

## 10. Conclusion

Successfully implemented two reusable AI chains
for the StudyBuddy project.

The explain_chain generates educational explanations
based on the learner's level, while the study_chain
converts those explanations into three revision points.

Also successfully tested batch processing on three
different topics: Tokens, Temperature in LLMs and
Context Window.

This implementation is an important step towards
developing StudyBuddy into an intelligent,
AI-powered learning assistant.

## 11. Resources

- https://docs.langchain.com/
- https://www.anthropic.com/engineering/building-effective-agents
- https://python.langchain.com/
