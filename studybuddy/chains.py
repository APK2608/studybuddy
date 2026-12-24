
# studybuddy/chains.py

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm


# Initialize the LLM
llm = get_llm(temperature=0.3)

# Initialize output parser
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
