import streamlit as st
from groq import Groq

client = Groq(api_key="sk_kaLDyMEbqIImfPkKoZrmWGdyb3FYC7W7Kf7oYhnIqJdTaQ8t17y")


st.title("🤖 AI Resume Analyzer")


resume_text = st.text_area("Paste your Resume")
job_text = st.text_area("Paste Job Description (optional)")


if st.button("Analyze"):

    if not resume_text:
        st.error("Please enter resume text")
    else:

        prompt = """
        You are a professional resume reviewer.

        Analyze the resume and (if provided) compare with job description.

        Provide:
        - Resume Score (out of 10)
        - Strengths
        - Weaknesses
        - Suggestions
        """

        user_content = f"Resume:\n{resume_text}"

        if job_text:
            user_content += f"\n\nJob Description:\n{job_text}"


        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": user_content}
            ]
        )

        result = response.choices[0].message.content

        st.subheader("📊 Analysis Result")
        st.write(result)