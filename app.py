
import streamlit as st
import json
import os

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm

from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_documents
)

from studybuddy.loaders import load_all


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)


# DAY 11 RAG MODE
if st.sidebar.checkbox("Ask my notes", key="day11_rag"):
    from studybuddy.rag import ask_notes, source_label

    st.title("StudyBuddy v0.2")
    st.caption("Ask questions grounded in your notes")

    question = st.text_input("Ask my notes")

    if st.button("Search notes", key="rag_search"):
        if question.strip():
            try:
                with st.spinner("Searching your notes..."):
                    st.session_state["rag_result"] = ask_notes(
                        question
                    )
            except Exception as error:
                st.error(str(error))

    result = st.session_state.get("rag_result")

    if result:
        st.markdown(result["answer"])

        with st.expander("Retrieved source passages"):
            for doc in result["sources"]:
                st.markdown("**" + source_label(doc) + "**")
                st.write(doc.page_content)
                st.divider()

    st.stop()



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
# 5. SESSION STATE INITIALIZATION
# --------------------------------

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "document_summary" not in st.session_state:
    st.session_state.document_summary = None

if "summary_sources" not in st.session_state:
    st.session_state.summary_sources = []


# --------------------------------
# 6. SIDEBAR
# --------------------------------

with st.sidebar:

    st.header("📚 Study Modes")

    mode = st.radio(
        "Choose your learning mode",
        [
            "Chat",
            "Explain",
            "Flashcards",
            "Summarise Notes"
        ]
    )

    st.divider()

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):

        st.session_state.messages = []

        save_chat_history([])

        st.rerun()

    st.caption("StudyBuddy v0.2")


# --------------------------------
# 7. CHAT MODE
# --------------------------------

if mode == "Chat":

    st.subheader("💬 Chat with StudyBuddy")

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    if question := st.chat_input(
        "What would you like to study?"
    ):

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        save_chat_history(
            st.session_state.messages
        )

        with st.chat_message("user"):
            st.write(question)

        history = [
            SystemMessage(content=SYSTEM_PROMPT)
        ]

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

            with st.spinner(
                "StudyBuddy is thinking..."
            ):

                try:

                    response = llm.invoke(history)

                    reply = response.content

                    st.write(reply)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": reply
                    })

                    save_chat_history(
                        st.session_state.messages
                    )

                except Exception as error:

                    st.error(f"Error: {error}")


# --------------------------------
# 8. EXPLAIN MODE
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

    if st.button(
        "🚀 Explain Topic",
        use_container_width=True
    ):

        if topic.strip():

            with st.spinner(
                "StudyBuddy is preparing your explanation..."
            ):

                try:

                    result = study_chain.invoke({
                        "topic": topic,
                        "level": level
                    })

                    st.success(
                        "Your revision notes are ready!"
                    )

                    st.markdown("### 📖 Revision Notes")

                    st.markdown(result)

                except Exception as error:

                    st.error(
                        f"Error generating explanation: {error}"
                    )

        else:

            st.warning("Please enter a topic.")


# --------------------------------
# 9. FLASHCARDS MODE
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

    if st.button(
        "✨ Generate Flashcards",
        use_container_width=True
    ):

        if topic.strip():

            with st.spinner(
                "Creating your flashcards..."
            ):

                try:

                    result = make_flashcards(
                        topic=topic,
                        number_of_cards=number_of_cards,
                        level=level
                    )

                    st.session_state.flashcards = result

                except Exception as error:

                    st.error(
                        f"Flashcard generation failed: {error}"
                    )

                    st.session_state.flashcards = None

        else:

            st.warning("Please enter a topic.")

    if st.session_state.flashcards:

        flashcard_set = st.session_state.flashcards

        st.success(
            f"Generated {len(flashcard_set.cards)} flashcards!"
        )

        st.markdown(
            f"### 📚 {flashcard_set.topic}"
        )

        for index, card in enumerate(
            flashcard_set.cards,
            start=1
        ):

            with st.expander(
                f"📝 Flashcard {index}: {card.question}"
            ):

                st.markdown("**Question**")

                st.write(card.question)

                st.divider()

                st.markdown("**Answer**")

                st.write(card.answer)

        st.balloons()


# --------------------------------
# 10. SUMMARISE NOTES MODE
# --------------------------------

elif mode == "Summarise Notes":

    st.subheader("📖 Summarise My Notes")

    st.write(
        """
        Upload your study materials into the data folder
        and StudyBuddy will read and summarise them
        using AI.
        """
    )

    st.info(
        "Supported file formats: PDF and TXT. "
        "Place your documents inside the data/ folder."
    )

    # Load documents
    try:

        documents = load_all("data")

        if documents:

            # Collect unique document sources
            sources = sorted(set(
                doc.metadata.get("source", "Unknown")
                for doc in documents
            ))

            st.success(
                f"Found {len(documents)} document pages "
                f"from {len(sources)} files."
            )

            st.markdown("### 📂 Available Documents")

            for source in sources:
                st.write(f"📄 {os.path.basename(source)}")

            st.divider()

            # Summarisation button
            if st.button(
                "✨ Summarise My Notes",
                use_container_width=True
            ):

                with st.spinner(
                    "StudyBuddy is reading your documents..."
                ):

                    try:

                        summary = summarise_documents(
                            documents
                        )

                        st.session_state.document_summary = summary

                        st.session_state.summary_sources = sources

                    except Exception as error:

                        st.error(
                            f"Summarisation failed: {error}"
                        )

            # Display generated summary
            if st.session_state.document_summary:

                st.success(
                    "Your summary is ready!"
                )

                st.markdown("### 📝 StudyBuddy Summary")

                st.markdown(
                    st.session_state.document_summary
                )

                st.download_button(
                    label="⬇️ Download Summary",
                    data=st.session_state.document_summary,
                    file_name="studybuddy_summary.txt",
                    mime="text/plain",
                    use_container_width=True
                )

                st.caption(
                    "Sources: " +
                    ", ".join(
                        os.path.basename(source)
                        for source in st.session_state.summary_sources
                    )
                )

        else:

            st.warning(
                "No PDF or TXT documents found. "
                "Add your documents to the data/ folder."
            )

    except Exception as error:

        st.error(
            f"Error loading documents: {error}"
        )
