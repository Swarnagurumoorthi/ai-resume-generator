# AI Resume Generator Using Generative AI

## Project Overview

The AI Resume Generator Using Generative AI is a web-based application developed using Python, Streamlit, and the Groq API. The application enables users to generate professional and ATS-friendly resumes by entering their personal, educational, and professional details.

In addition to resume generation, the application evaluates the generated resume using an ATS Score Checker, compares it with a user-provided job description, and provides suggestions for improvement. Users can also download the generated resume in PDF format.

This project aims to simplify the resume creation process while helping job seekers improve the quality of their resumes according to industry standards.



## Features

* AI-based resume generation
* ATS-friendly resume formatting
* Multiple resume templates

* Modern
* Professional
* Student
* ATS score analysis
* Job description matching
* Resume improvement suggestions
* Resume download in PDF format
* User-friendly interface



## Technologies Used

* Python
* Streamlit
* Groq API (Llama 3.3 Model)
* ReportLab
* Generative AI
* Prompt Engineering



## Project Structure

```text
AI-Resume-Generator/

│── app.py
│── generator.py
│── ats_checker.py
│── jd_matcher.py
│── pdf_generator.py
│── requirements.txt
│── README.md
```



## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Resume-Generator.git
```

### Navigate to the Project Directory

```bash
cd AI-Resume-Generator
```

### Install the Required Packages

```bash
pip install -r requirements.txt
```

### Configure the API Key

Store your Groq API key securely using Streamlit Secrets.

```toml
GROQ_API_KEY="YOUR_GROQ_API_KEY"
```

### Run the Application

```bash
streamlit run app.py
```



## Working Procedure

1. Enter personal and professional information.
2. Select a preferred resume template.
3. Click the "Generate Resume" button.
4. The application generates an ATS-friendly resume using Generative AI.
5. The ATS Score Checker evaluates the generated resume.
6. The Job Description Matcher compares the resume with the provided job description and identifies matching and missing skills.
7. Download the generated resume as a PDF.



## Modules

### Resume Generator

Generates a professional resume based on the user-provided information using the Groq Large Language Model.

### ATS Score Checker

Analyzes the generated resume and provides:

* ATS Score
* Resume strengths
* Areas for improvement
* Suggestions to improve ATS compatibility

### Job Description Matcher

Compares the generated resume with a given job description and provides:

* Match score
* Matching skills
* Missing skills
* Recommendations to improve the resume

### PDF Generator

Converts the generated resume into a downloadable PDF document.



## Future Enhancements

* User authentication
* Resume history and storage
* Cover letter generation
* LinkedIn profile optimization
* Additional resume templates
* Multi-language support
* Cloud deployment
* Resume analytics dashboard



## Author

Suwarna Lakshmi G

M.Tech in Data Science

Amity University Noida



## License

This project is developed for academic and educational purposes. It may be modified and extended for personal learning or future development.


