import streamlit as st

st.set_page_config(page_title="StudyBuddy", page_icon="📚")
st.title("StudyBuddy")
st.caption("Your 14-day AI study companion")

question = st.chat_input("What would you like to study?")
if question:
    st.chat_message("user").write(question)
    st.chat_message("assistant").write(
        "StudyBuddy is ready to be connected to its chat workflow."
    )
