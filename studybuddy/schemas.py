from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short study question")
    answer: str = Field(description="A concise answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str
    options: list[str] = Field(description="Four answer options")
    correct_answer: str
    explanation: str


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]
