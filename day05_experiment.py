from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()

# Generate structured flashcards
print("\n===== FLASHCARD GENERATION =====")

card_maker = llm.with_structured_output(FlashcardSet)

cards = card_maker.invoke(
    "Create 5 beginner flashcards about Large Language Models. "
    "Include clear questions and concise answers."
)

print("Topic:", cards.topic)

for i, card in enumerate(cards.cards, 1):
    print(f"\nCard {i}")
    print("Q:", card.question)
    print("A:", card.answer)


# Generate structured quiz
print("\n===== QUIZ GENERATION =====")

quiz_maker = llm.with_structured_output(QuizSet)

quiz = quiz_maker.invoke(
    "Create 3 beginner multiple-choice questions about "
    "Generative AI. Each question must have exactly four "
    "options, one correct answer and a short explanation."
)

print("Topic:", quiz.topic)

for i, question in enumerate(quiz.questions, 1):
    print(f"\nQuestion {i}: {question.question}")

    for option in question.options:
        print("-", option)

    print("Correct Answer:", question.correct_answer)
    print("Explanation:", question.explanation)


# Validate structured output
assert len(cards.cards) == 5
assert len(quiz.questions) == 3

for question in quiz.questions:
    assert len(question.options) == 4
    assert question.correct_answer in question.options

print("\nDay 5 experiments completed successfully!")
