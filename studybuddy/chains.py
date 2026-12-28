
# studybuddy/chains.py

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import (
    StrOutputParser,
    PydanticOutputParser
)
from langchain_core.runnables import RunnableLambda

from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet


# --------------------------------
# 1. LLM INITIALIZATION
# --------------------------------

llm = get_llm(temperature=0.3)

parser = StrOutputParser()


# --------------------------------
# 2. EXPLAIN CHAIN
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
# 3. STUDY CHAIN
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
# 4. FLASHCARD GENERATION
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


def make_flashcards(
    topic,
    number_of_cards=5,
    level="Beginner"
):
    result = flashcard_chain.invoke({
        "topic": topic,
        "number_of_cards": number_of_cards,
        "level": level
    })

    return result


# --------------------------------
# 5. SUMMARISATION CHAIN
# --------------------------------

summarise_prompt = ChatPromptTemplate.from_template(
    """
    You are StudyBuddy, an educational document summarisation assistant.

    Summarise the following content for a student.

    Structure your response using:

    1. Document Overview
    2. Main Concepts
    3. Important Definitions
    4. Key Points
    5. Practical Examples
    6. Final Takeaways

    Instructions:
    - Use beginner-friendly language.
    - Preserve important technical information.
    - Do not invent facts.
    - Avoid unnecessary repetition.

    Content:
    {text}
    """
)

summarise_chain = (
    summarise_prompt
    | llm
    | parser
)


# --------------------------------
# 6. MAP-REDUCE SUMMARISATION
# --------------------------------

def summarise_documents(documents):

    if not documents:
        return "No documents found."

    # Extract text from documents
    full_text = "\n\n".join(
        doc.page_content
        for doc in documents
        if doc.page_content.strip()
    )

    if not full_text.strip():
        return "No readable text found in the documents."

    # Split into manageable chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=4000,
        chunk_overlap=300
    )

    chunks = splitter.split_text(full_text)

    # MAP: Summarise each chunk
    chunk_summaries = summarise_chain.batch(
        [
            {"text": chunk}
            for chunk in chunks
        ],
        config={
            "max_concurrency": 3
        }
    )

    # REDUCE: Summarise the chunk summaries
    final_summary = summarise_chain.invoke({
        "text": "\n\n".join(chunk_summaries)
    })

    return final_summary
