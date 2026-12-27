
# studybuddy/chains.py

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import (
    StrOutputParser,
    PydanticOutputParser
)
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet


# --------------------------------
# LLM INITIALIZATION
# --------------------------------

llm = get_llm(temperature=0.3)

parser = StrOutputParser()


# --------------------------------
# CHAIN 1: EXPLAIN CHAIN
# --------------------------------

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are StudyBuddy, an intelligent learning assistant.

        Explain the given topic to a learner at the specified
        educational level: {level}.

        Guidelines:
        - Use simple and understandable language.
        - Include a practical example.
        - Keep the explanation under 120 words.
        - Adjust technical depth according to the learner's level.
        """
    ),
    (
        "human",
        "Explain the following topic: {topic}"
    )
])

explain_chain = explain_prompt | llm | parser


# --------------------------------
# CHAIN 2: STUDY CHAIN
# --------------------------------

revision_prompt = ChatPromptTemplate.from_template(
    """
    You are StudyBuddy, a revision assistant.

    Convert the following explanation into exactly
    three short and useful revision points.

    Requirements:
    - Use bullet points.
    - Include the most important concepts.
    - Make each point easy to remember.
    - Avoid unnecessary details.

    Explanation:
    {text}
    """
)

study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | revision_prompt
    | llm
    | parser
)


# --------------------------------
# CHAIN 3: FLASHCARD GENERATION
# --------------------------------

flashcard_parser = PydanticOutputParser(
    pydantic_object=FlashcardSet
)

flashcard_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are StudyBuddy, an expert educational flashcard creator.

        Generate accurate, useful and beginner-friendly flashcards.

        Requirements:
        - Create exactly the requested number of cards.
        - Questions must test important concepts.
        - Answers must be short and understandable.
        - Avoid duplicate questions.
        - Use practical examples when useful.
        - Follow the requested educational level.

        Return the result in the required structured format.

        {format_instructions}
        """
    ),
    (
        "human",
        """
        Topic: {topic}
        Educational level: {level}
        Number of flashcards: {number_of_cards}

        Generate the flashcards.
        """
    )
])

flashcard_chain = (
    flashcard_prompt.partial(
        format_instructions=flashcard_parser.get_format_instructions()
    )
    | llm
    | flashcard_parser
)


# --------------------------------
# FUNCTION: MAKE FLASHCARDS
# --------------------------------

def make_flashcards(
    topic,
    number_of_cards=5,
    level="Beginner"
):
    """
    Generate structured flashcards for a given topic.

    Returns a FlashcardSet containing:
    - topic
    - cards
    """

    result = flashcard_chain.invoke({
        "topic": topic,
        "number_of_cards": number_of_cards,
        "level": level
    })

    return result
