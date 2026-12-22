
# Day 02 – Connecting an LLM with Python

**Date:** 22 December 2026

## 1. Objective

Connect a Large Language Model to Python using LangChain and Groq.

## 2. Technologies Used

- Python
- LangChain
- LangChain-Groq
- Groq API
- python-dotenv
- Qwen 3.8 27B

## 3. Environment Setup

Created a Python virtual environment using:

`python -m venv .venv`

Installed the required packages and configured the Groq API key using environment variables.

## 4. Understanding System Messages

A system message defines the behaviour, personality and instructions that guide an LLM's responses.

Tested three different personalities using the same question.

### Experiment 1 – Patient Teacher

System message: Patient teacher for beginners.

Observation:
Think of an LLM as a super-smart autocomplete that has read a huge amount of text.
It predicts the next likely word based on the words before it, creating coherent sentences.
It doesn't truly "understand" meaning but is very good at mimicking human conversation.

### Experiment 2 – Strict Examiner

System message: Strict examiner.

Observation:
A Large Language Model is a deep neural network trained on vast corpora to predict the next token in a sequence.
It learns statistical patterns of language, enabling it to generate coherent text, code, or structured data.
Its performance relies on scale, specifically the volume of training data and parameter count.

### Experiment 3 – Cricket Friend

System message: Explains concepts using cricket examples.

Observation:
Think of an LLM as a cricket commentator who has read every match report ever written.
It doesn't know the rules by heart, but it predicts the next word like guessing the next ball based on the batsman's stance.
It’s a pattern-matching machine that completes the sentence, not a player who actually hits the ball.

## 5. Temperature Experiment

Used the same model and question with two temperature settings.

### Temperature 0

Observation:
An LLM is a computer program that has read a huge amount of text to learn how language works.
It predicts the next likely word in a sentence based on the words that came before it.
This allows it to write, answer questions, and chat with you in a way that sounds very human.

### Temperature 1

Observation:
An LLM is a smart computer program trained on massive amounts of text.
It learns patterns to predict which words should come next in a sentence.
This allows it to write, answer questions, and create new content for you.

### Comparison

The Consistency is its a computer program it was being said about the LLM
The structured output is being get on the temperature 1

## 6. Project Implementation

Created `studybuddy/llm.py` with a reusable `get_llm()` function.

The function loads the API key from environment variables and returns a configured Groq chat model.

## 7. Key Learnings

- Learned how to connect an LLM with Python.
- Understood the role of LangChain.
- Learned how system messages influence LLM behaviour.
- Experimented with temperature settings.
- Learned to protect API keys using environment variables.
- Created a reusable LLM integration module for StudyBuddy.

## 8. Files Created

- `studybuddy/llm.py`
- `studybuddy/__init__.py`
- `day02_experiment.py`
- `.env.example`
- `.gitignore`
- `requirements.txt`
- `daily/day02.md`

## 9. Conclusion

Successfully connected a cloud-hosted LLM to Python and explored how system messages and temperature settings influence generated responses.

## 10. Resources

- https://console.groq.com/docs/models
- https://python.langchain.com/
- https://pypi.org/project/python-dotenv/