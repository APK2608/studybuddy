
from studybuddy.chains import explain_chain, study_chain


# --------------------------------
# TEST 1: EXPLAIN CHAIN
# --------------------------------

print("\n===== EXPLAIN CHAIN =====")

result = explain_chain.invoke({
    "level": "college",
    "topic": "Embeddings"
})

print(result)


# --------------------------------
# TEST 2: STUDY CHAIN
# --------------------------------

print("\n===== STUDY CHAIN =====")

result = study_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print(result)


# --------------------------------
# TEST 3: BATCH PROCESSING
# --------------------------------

print("\n===== BATCH PROCESSING =====")

topics = [
    {
        "level": "college",
        "topic": "Tokens"
    },
    {
        "level": "college",
        "topic": "Temperature in LLMs"
    },
    {
        "level": "college",
        "topic": "Context Window"
    }
]

results = study_chain.batch(topics)

for topic, result in zip(topics, results):

    print("\nTopic:", topic["topic"])
    print("Revision Points:")
    print(result)
    print("-" * 50)


print("\nDay 4 experiments completed!")
