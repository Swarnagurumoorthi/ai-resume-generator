import streamlit as st
from groq import Groq

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

def match_job_description(resume_text, job_description):

    prompt = f"""
    Compare the following resume with the job description.

    Give:

    1. Match Score out of 100
    2. Matching Skills
    3. Missing Skills
    4. Strengths
    5. Suggestions to improve the resume for this job

    Resume:
    {resume_text}

    Job Description:
    {job_description}
    """

    try:

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {e}"