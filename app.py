
import streamlit as st
import json
import os

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm
from studybuddy.chains import study_chain, make_flashcards


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy")
st.caption("Your 14-day AI study companion")


# --------------------------------
# 2. STUDYBUDDY PERSONA
# --------------------------------

SYSTEM_PROMPT = """
You are StudyBuddy, a friendly and supportive AI study assistant.

- Explain concepts in simple language.
- Encourage learners.
- Give practical examples.
- Never discourage students.
- Be honest when you don't know something.
- End explanations with a check-your-understanding question.

Your goal is to help students learn.
"""


# --------------------------------
# 3. LLM INITIALIZATION
# --------------------------------

@st.cache_resource
def load_llm():
    return get_llm()


llm = load_llm()


# --------------------------------
# 4. CHAT HISTORY PERSISTENCE
# --------------------------------

CHAT_FILE = "chat_history.json"


def load_chat_history():

    if os.path.exists(CHAT_FILE):

        try:
            with open(CHAT_FILE, "r", encoding="utf-8") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            return []

    return []


def save_chat_history(messages):

    with open(CHAT_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4)


if "messages" not in st.session_state:
    st.session_state.messages = load_chat_history()


# --------------------------------
# 5. SIDEBAR
# --------------------------------

with st.sidebar:

    st.header("📚 Study Modes")

    mode = st.radio(
        "Choose your learning mode",
        ["Chat", "Explain", "Flashcards"]
    )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        save_chat_history([])

        st.rerun()

    st.caption("StudyBuddy v0.1")


# --------------------------------
# 6. CHAT MODE
# --------------------------------

if mode == "Chat":

    st.subheader("💬 Chat with StudyBuddy")

    # Display previous conversation

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    # Accept new question

    if question := st.chat_input("What would you like to study?"):

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        save_chat_history(st.session_state.messages)

        with st.chat_message("user"):
            st.write(question)

        history = [
            SystemMessage(content=SYSTEM_PROMPT)
        ]

        # Send last four conversation messages

        for message in st.session_state.messages[-4:]:

            if message["role"] == "user":

                history.append(
                    HumanMessage(content=message["content"])
                )

            else:

                history.append(
                    AIMessage(content=message["content"])
                )

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                try:

                    response = llm.invoke(history)

                    reply = response.content

                    st.write(reply)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": reply
                    })

                    save_chat_history(st.session_state.messages)

                except Exception as error:

                    st.error(f"Error: {error}")


# --------------------------------
# 7. EXPLAIN MODE
# --------------------------------

elif mode == "Explain":

    st.subheader("💡 Explain a Topic")

    st.write(
        "Understand difficult concepts through "
        "simple explanations and revision points."
    )

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Generative AI"
    )

    level = st.selectbox(
        "Select your learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("🚀 Explain Topic", use_container_width=True):

        if topic.strip():

            with st.spinner("StudyBuddy is preparing your explanation..."):

                try:

                    result = study_chain.invoke({
                        "topic": topic,
                        "level": level
                    })

                    st.success("Your revision notes are ready!")

                    st.markdown("### 📖 Revision Notes")

                    st.markdown(result)

                except Exception as error:

                    st.error(f"Error generating explanation: {error}")

        else:

            st.warning("Please enter a topic.")


# --------------------------------
# 8. FLASHCARDS MODE
# --------------------------------

elif mode == "Flashcards":

    st.subheader("🧠 Flashcard Generator")

    st.write(
        "Generate question-and-answer flashcards "
        "to test your knowledge."
    )

    topic = st.text_input(
        "Enter a topic",
        placeholder="Example: Python Programming"
    )

    level = st.selectbox(
        "Select difficulty level",
        ["Beginner", "Intermediate", "Advanced"],
        key="flashcard_level"
    )

    number_of_cards = st.slider(
        "Number of flashcards",
        min_value=3,
        max_value=15,
        value=5
    )

    if st.button("✨ Generate Flashcards", use_container_width=True):

        if topic.strip():

            with st.spinner("Creating your flashcards..."):

                try:

                    result = make_flashcards(
                        topic=topic,
                        number_of_cards=number_of_cards,
                        level=level
                    )

                    st.session_state.flashcards = result

                except Exception as error:

                    st.error(f"Flashcard generation failed: {error}")

                    st.session_state.flashcards = None

        else:

            st.warning("Please enter a topic.")

    # Display generated flashcards

    if st.session_state.get("flashcards"):

        flashcard_set = st.session_state.flashcards

        st.success(
            f"Generated {len(flashcard_set.cards)} flashcards!"
        )

        st.markdown(f"### 📚 {flashcard_set.topic}")

        for index, card in enumerate(flashcard_set.cards, start=1):

            with st.expander(
                f"📝 Flashcard {index}: {card.question}"
            ):

                st.markdown("**Question**")

                st.write(card.question)

                st.divider()

                st.markdown("**Answer**")

                st.write(card.answer)

        st.balloons()
