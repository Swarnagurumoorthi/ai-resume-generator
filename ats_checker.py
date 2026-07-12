import streamlit as st
from groq import Groq

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

def check_ats(resume_text):

    prompt = f"""
    Analyze the following resume.

    Give:

    1. ATS Score out of 100
    2. Strengths
    3. Weaknesses
    4. Suggestions for improvement

    Resume:

    {resume_text}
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