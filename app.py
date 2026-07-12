import streamlit as st

from generator import generate_resume
from ats_checker import check_ats
from jd_matcher import match_job_description
from pdf_generator import create_pdf

st.title("AI Resume Generator")

template = st.selectbox(
    "Choose Resume Template",
    ["Modern", "Professional", "Student"]
)

st.header("Enter Your Details")

name = st.text_input("Enter Your Name")
email = st.text_input("Enter Your Email")
phone = st.text_input("Enter Your Phone Number")
age = st.text_input("Enter Your Age")

linkedin = st.text_input("LinkedIn Profile URL")
github = st.text_input("GitHub Profile URL")

career_objective = st.text_area("Career Objective")
education = st.text_area("Education")
skills = st.text_area("Skills")
projects = st.text_area("Projects")
experience = st.text_area("Experience")

job_description = st.text_area(
    "Paste Job Description Here"
)

if st.button("Generate Resume"):

    if template == "Modern":
        template_instruction = """
        Use a modern clean resume style with clear headings and professional formatting.
        """

    elif template == "Professional":
        template_instruction = """
        Use a professional corporate resume style suitable for experienced professionals.
        """

    else:
        template_instruction = """
        Focus on education, projects and skills. Suitable for students and freshers.
        """

    prompt = f"""
    {template_instruction}

    Create a professional ATS-friendly resume.

    Candidate Details:

    Name: {name}
    Age: {age}
    Email: {email}
    Phone: {phone}

    LinkedIn: {linkedin}
    GitHub: {github}

    Career Objective:
    {career_objective}

    Education:
    {education}

    Skills:
    {skills}

    Projects:
    {projects}

    Experience:
    {experience}

    Instructions:
    1. Create a professional summary.
    2. Improve grammar and wording.
    3. Make the resume ATS-friendly.
    4. Use proper resume sections.
    5. Format professionally.
    """

    resume = generate_resume(prompt)

    ats_result = check_ats(resume)

    jd_result = match_job_description(
        resume,
        job_description
    )

    st.subheader("Generated Resume")

    st.text_area(
        "Resume Output",
        resume,
        height=500
    )

    st.subheader("ATS Analysis")

    st.text_area(
        "ATS Score & Suggestions",
        ats_result,
        height=300
    )

    st.subheader("Job Description Matching")

    st.text_area(
        "JD Match Analysis",
        jd_result,
        height=300
    )

    pdf_file = create_pdf(resume)

    with open(pdf_file, "rb") as file:

        st.download_button(
            label="Download Resume PDF",
            data=file,
            file_name="Resume.pdf",
            mime="application/pdf"
        )