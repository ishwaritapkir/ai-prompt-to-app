import streamlit as st
from prompts import (
    resume_review_prompt,
    interview_prep_prompt,
    study_helper_prompt
)

st.set_page_config(page_title="AI Student Assistant")

st.title("🤖 AI Student Assistant")
st.write("Prompt-to-App Project using Prompt Engineering")

option = st.selectbox(
    "Choose a task",
    ["Resume Review", "Interview Preparation", "Study Helper"]
)

user_input = st.text_area("Enter your text / topic here")

if st.button("Generate"):
    if option == "Resume Review":
        output = resume_review_prompt(user_input)

    elif option == "Interview Preparation":
        output = interview_prep_prompt(user_input)

    else:
        output = study_helper_prompt(user_input)

    st.subheader("AI Generated Prompt")
    st.code(output)
