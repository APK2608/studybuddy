
# Day 2 - StudyBuddy LLM Experiments

from studybuddy.llm import get_llm


question = "Explain what an LLM is in 3 short lines."


# EXPERIMENT 1: Three different system messages

personalities = {
    "Patient Teacher":
        "You are a patient teacher who explains everything "
        "in simple language for absolute beginners.",

    "Strict Examiner":
        "You are a strict examiner. Explain concepts "
        "accurately, formally and directly. Avoid unnecessary words.",

    "Cricket Friend":
        "You are a friendly person who explains every concept "
        "using cricket examples and analogies."
}


print("\n===== EXPERIMENT 1: SYSTEM MESSAGES =====")

llm = get_llm(temperature=0.3)

for name, system_message in personalities.items():

    print(f"\n--- {name} ---")

    response = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print(response.content)


# EXPERIMENT 2: Temperature comparison

print("\n===== EXPERIMENT 2: TEMPERATURE =====")

patient_prompt = personalities["Patient Teacher"]

for temperature in [0, 1]:

    print(f"\n--- Temperature: {temperature} ---")

    llm = get_llm(temperature=temperature)

    response = llm.invoke([
        ("system", patient_prompt),
        ("human", question)
    ])

    print(response.content)
