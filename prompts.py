def resume_review_prompt(resume_text):
    return f"""
Act as a professional resume reviewer.
Review the following resume and suggest improvements.
Use bullet points and simple English.

Resume:
{resume_text}
"""


def interview_prep_prompt(topic):
    return f"""
Act as a technical interviewer.
Create 5 interview questions and answers on {topic}.
Difficulty: Beginner to Intermediate.
"""


def study_helper_prompt(topic):
    return f"""
Act as a study mentor.
Explain {topic} in simple English with examples.
"""
