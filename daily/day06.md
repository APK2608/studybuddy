
# Day 06 - Chat History and Memory in LLMs

## 🎯 Objective

Build a terminal-based conversational chatbot called StudyBuddy that maintains conversation history and understands how history trimming affects an LLM's ability to recall previous information.

## 📚 What I Learned

- What conversation history is and why LLMs need it.
- How system messages define an AI assistant's personality and behaviour.
- How to maintain conversation history using LangChain.
- How to use SystemMessage, HumanMessage and AIMessage.
- How to implement history trimming.
- How limited context affects information recall.
- Why LLMs do not automatically remember previous API requests.

## 🧱 Project Implementation

Created `studybuddy/chat.py`.

### 1. StudyBuddy System Persona

Defined a system prompt with the following characteristics:

- Friendly, patient and supportive.
- Explains concepts in simple language.
- Encourages students to keep learning.
- Provides practical examples.
- Avoids unnecessary technical jargon.
- Ends explanations with a check-your-understanding question.
- Admits when it doesn't know something.

### 2. Terminal Chat Loop

Implemented an interactive terminal chatbot that:

- Accepts user messages.
- Sends conversation history to the LLM.
- Displays assistant responses.
- Maintains updated conversation history.
- Supports exiting the chat using `exit`.

### 3. Conversation History

Used LangChain message types:

- `SystemMessage` - Defines StudyBuddy's persona.
- `HumanMessage` - Stores user messages.
- `AIMessage` - Stores assistant responses.

### 4. History Trimming

Implemented a configurable `trim_history()` function.

```python
def trim_history(history, max_messages=4):

    system_message = history[0]
    conversation = history[1:]

    if max_messages is None:
        return history

    return [system_message] + conversation[-max_messages:]
```

The trimming function preserves the system message and the specified number of recent conversation messages.

## 🧪 Memory Experiments

### Experiment 1: Without History Trimming

Configuration:

`MAX_MESSAGES = None`

Test conversation:

1. My name is Prajan.
2. My exam is on January 15, 2027.
3. Explain what an API is.
4. What is Python?
5. What is my name and when is my exam?

Observation:

StudyBuddy successfully retrieved my name and exam date because the previous conversation messages were available in the history.

Result: Successful recall.

### Experiment 2: With History Trimming

Configuration:

`MAX_MESSAGES = 4`

Test conversation:

1. My name is Prajan.
2. My exam is on January 15, 2027.
3. Explain what an API is.
4. What is Python?
5. Tell me something interesting about AI.
6. What is machine learning?
7. What is my name and when is my exam?

Observation:

StudyBuddy could no longer reliably retrieve my original name and exam date because the older messages had been removed from the conversation history.

Result: Older information was forgotten.

## 🔍 Key Findings

| Feature | Without Trimming | With Trimming |
|---|---|---|
| Conversation history | Complete | Limited |
| Older information | Available | May be removed |
| Context provided | Larger | Smaller |
| Memory recall | Better | Depends on retained messages |

## 💡 Key Takeaway

LLMs do not automatically retain previous conversation context between independent requests.

Applications must send relevant conversation history with each request to maintain conversational continuity.

History trimming helps control context size and token usage, but removing older messages can cause the chatbot to lose access to previously shared information.

## 🛠️ Technologies Used

- Python
- LangChain
- Groq LLM
- PowerShell
- Git and GitHub

## 📁 Files Created

- `studybuddy/chat.py`
- `daily/day06.md`

## ✅ Day 06 Checklist

- [x] Created StudyBuddy system persona.
- [x] Implemented terminal chat loop.
- [x] Maintained conversation history.
- [x] Implemented history trimming.
- [x] Added configurable message limits.
- [x] Tested memory without trimming.
- [x] Tested memory with trimming.
- [x] Compared memory retention results.
- [ ] Pushed updated files to GitHub.
- [ ] Published Day 6 learning update on LinkedIn.

## 🚀 Next Step

Explore more advanced memory mechanisms and learn how AI agents can retain useful information beyond a limited conversation window.
