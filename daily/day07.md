# Day 7 – StudyBuddy v0.1 🚀
## Mini Project: Browser-Based AI Study Application

### 📖 Today's Learning

Today, I explored Streamlit and learned how to transform a Python-based AI chatbot into an interactive browser-based application.

Key concepts covered:

- Streamlit fundamentals and application development.
- Chat interfaces using `st.chat_input` and `st.chat_message`.
- Application state management using `st.session_state`.
- Maintaining conversation history across browser refreshes.
- Creating interactive sidebars and multiple application modes.
- Integrating existing LangChain chains into Streamlit.
- Generating structured outputs using Pydantic.
- Keeping API credentials separate from application code.

### 🛠️ Today's StudyBuddy Implementation

### 💬 1. Chat Mode

Transformed the previous terminal-based chatbot into a browser-based conversational AI application.

Implemented:
- Interactive chat interface using Streamlit.
- Groq LLM integration.
- Custom StudyBuddy system persona.
- Conversation history using `SystemMessage`, `HumanMessage` and `AIMessage`.
- JSON-based chat-history storage.
- History management to control the context sent to the LLM.

### 💡 2. Explain Mode

Integrated the existing `study_chain` from `studybuddy/chains.py`.

Implemented:
- Topic-based explanation generation.
- Beginner, Intermediate and Advanced learning levels.
- Three concise revision points.
- Simple and understandable explanations.

### 🧠 3. Flashcards Mode

Implemented an AI-powered flashcard generation workflow.

Implemented:
- Topic-based flashcard generation.
- Customizable number of flashcards.
- Multiple difficulty levels.
- Structured output using Pydantic `FlashcardSet`.
- Expandable question-and-answer cards using `st.expander()`.

### ⚙️ Technologies Used

- Python
- Streamlit
- LangChain
- Groq API
- Pydantic
- JSON
- Git and GitHub

### 💡 Key Takeaway

Streamlit makes it possible to turn Python-based AI workflows into interactive web applications without manually building a frontend using HTML, CSS and JavaScript.

I also learned how to reuse existing LangChain components instead of rebuilding the same AI functionality for different application interfaces.

### 🎯 Today's Achievement

Transformed StudyBuddy from a terminal-based conversational chatbot into a browser-based AI study companion with three learning modes:

1. Chat – Conversational AI assistance.
2. Explain – Topic-based revision notes.
3. Flashcards – AI-generated question-and-answer cards.

### 📌 Project Milestone

**StudyBuddy v0.1 – First Browser-Based AI Application**

Continuing to build StudyBuddy one feature at a time!

### 🔜 Next Steps

- Improve conversational memory.
- Add PDF-based learning.
- Implement AI-generated quizzes.
- Improve the user interface.
- Deploy StudyBuddy for public access.

**Challenge:** 14 Days of AI Agents – Phase 1  
**Organized by:** Indian Data Club and Codebasics