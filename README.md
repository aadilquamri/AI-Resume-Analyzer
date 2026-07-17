# 🤖 AI Resume Analyzer

> An AI-powered resume evaluation tool that provides intelligent feedback, resume scoring, and job description matching using Large Language Models.

---

## 📌 Overview

AI Resume Analyzer is a Generative AI application designed to help candidates improve their resumes using LLM-powered analysis.

The application analyzes resume content, identifies strengths and weaknesses, provides actionable improvement suggestions, and compares resumes against job descriptions to measure alignment with specific roles.

This project demonstrates practical implementation of AI APIs, prompt engineering, structured outputs, and user-focused AI product development.

---

# ✨ Features

## 📄 Resume Analysis
- Analyzes resume content using an LLM
- Identifies key strengths
- Highlights improvement areas
- Provides actionable recommendations

## 📊 Resume Scoring
- Generates an overall resume score
- Evaluates clarity, skills, experience, and presentation
- Helps users understand resume quality

## 🎯 Job Description Matching
- Compares resume against target job descriptions
- Identifies matching skills
- Detects missing skills
- Suggests improvements for better job alignment

## 🖥️ Interactive Interface
- Simple and user-friendly Streamlit interface
- Allows users to upload/paste resume content
- Displays structured AI-generated feedback

## 🛡️ Error Handling
- Handles empty inputs
- Handles missing files
- Handles API failures gracefully

---

# 🏗️ Project Architecture

            User Input
                |
                ↓
      Resume + Job Description
                |
                ↓
      Prompt Engineering Layer
                |
                ↓
          Groq LLM API
                |
                ↓
        AI Resume Analysis
                |
                ↓
      Structured Feedback Output

      
---

# 🛠️ Tech Stack

## Programming Language

- Python


## Artificial Intelligence

- Groq API
- Large Language Models (LLMs)
- Prompt Engineering


## Application Framework

- Streamlit


## Concepts Implemented

- API Integration
- Generative AI Applications
- Natural Language Processing
- AI Prompt Design
- Structured AI Responses
- Error Handling

---

# 📂 Project Structure

AI-Resume-Analyzer/
│
├── app.py # Streamlit user interface
├── main.py # Core application logic
├── resume.txt # Sample resume data
├── requirements.txt # Required Python packages
├── README.md # Project documentation
│
└── .env # API configuration


---

# ⚙️ Installation & Setup

## 1. Clone the repository

bash
# git clone https://github.com/yourusername/AI-Resume-Analyzer.git

# 2. Navigate into the project

cd AI-Resume-Analyzer

#3. Install Dependencies

Install the required Python packages:

pip install -r requirements.txt

#4. Configure API Key

Create a .env file in the project folder:

GROQ_API_KEY=your_api_key_here

# 5. Run the Application

Start the Streamlit application:

streamlit run app.py

The application will open in your browser.



# Example Output

📄 Resume Analysis


Resume Score: 8/10


Strengths:
✓ Strong Python foundation
✓ AI and API project experience
✓ Good understanding of backend concepts


Weaknesses:
- Limited measurable achievements
- Few industry-focused keywords


Suggestions:
- Add project impact metrics
- Improve achievement descriptions
- Include relevant technical skills
