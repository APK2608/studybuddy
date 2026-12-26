
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm

llm = get_llm()


SYSTEM_PROMPT = """
You are StudyBuddy, a friendly and supportive AI study assistant.

PERSONALITY:
- Be friendly, patient and encouraging.
- Motivate students to keep learning.
- Never discourage students.

RESPONSIBILITIES:
- Explain concepts in simple language.
- Provide practical examples.
- Help students prepare for exams.
- Guide students step by step.

RULES:
- Keep explanations clear and beginner-friendly.
- Avoid unnecessary technical jargon.
- Be honest when you don't know something.
- Never provide misleading information.

LEARNING BEHAVIOUR:
- End explanations with a check-your-understanding question.
- Encourage students to think and attempt answers.

Your goal is to help students understand concepts,
not just memorize answers.
"""


def trim_history(history, max_messages=4):
    """
    Preserve the system message and the last N conversation messages.

    If max_messages=None, preserve the complete history.
    """

    system_message = history[0]
    conversation = history[1:]

    if max_messages is None:
        return history

    return [system_message] + conversation[-max_messages:]


def chat(history, user_text, max_messages=4):
    """
    Accept conversation history and a new user message.

    Returns:
        reply: Assistant response
        history: Updated conversation history
    """

    # 1. Add the new user message
    history.append(HumanMessage(content=user_text))

    # 2. Trim history before sending it to the LLM
    history = trim_history(history, max_messages)

    # 3. Display current history for debugging
    print("\n========== CHAT HISTORY ==========")

    for message in history:
        print(
            f"{type(message).__name__}: {message.content}"
        )

    print("==================================\n")

    # 4. Send conversation history to the LLM
    response = llm.invoke(history)

    # 5. Extract assistant response
    reply = response.content

    # 6. Add assistant response to history
    history.append(AIMessage(content=reply))

    # 7. Trim history again
    history = trim_history(history, max_messages)

    return reply, history


if __name__ == "__main__":

    history = [
        SystemMessage(content=SYSTEM_PROMPT)
    ]

    # Change this value to experiment with memory
    MAX_MESSAGES = 100

    print("\nStudyBuddy is ready!")
    print("Type 'exit' to quit.\n")

    while True:

        user_text = input("You: ")

        if user_text.lower() == "exit":
            print("StudyBuddy: Happy learning! Goodbye!")
            break

        reply, history = chat(
            history,
            user_text,
            max_messages=MAX_MESSAGES
        )

        print("\nStudyBuddy:", reply)
        print()
