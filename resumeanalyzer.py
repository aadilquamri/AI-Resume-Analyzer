# from groq import Groq


# client = Groq(api_key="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")


# # Load resume
# with open("resume.txt", "r") as file:
#     resume = file.read()


# print("📄 AI Resume Analyzer\n")


# response = client.chat.completions.create(
#     model="llama-3.1-8b-instant",

#     messages=[
#         {
#             "role": "system",
#             "content": """
#             You are a professional resume reviewer.

#             Analyze the resume and give:
#             1. Strengths
#             2. Weaknesses
#             3. Suggestions for improvement

#             Be clear, structured, and practical.
#             """
#         },

#         {
#             "role": "user",
#             "content": f"Here is my resume:\n{resume}"
#         }
#     ]
# )


# answer = response.choices[0].message.content

# print("\n📊 Analysis Result:\n")
# print(answer)#

from groq import Groq

# 🔹 Setup client
client = Groq(api_key="sk_kaLDyMEbqIImfPkKoZrmWGdyb3FYC7W7Kf7oYhnIqJdTaQ8t17y")


# 🔹 Function: Get resume input
def get_input():
    try:
        with open("resume.txt", "r") as file:
            data = file.read().strip()

            if not data:
                print("❌ Resume file is empty.")
                return None

            return data

    except FileNotFoundError:
        print("❌ resume.txt file not found.")
        return None

def get_job_description():
    try:
        with open("job.txt", "r") as file:
            return file.read()
    except:
        return None

# 🔹 Function: Call LLM
def call_llm(resume_text, job_text):

    prompt = """
    You are a professional resume reviewer.

    Compare the resume with the job description.

    Provide:
    1. Resume Score (out of 10)
    2. Matching Skills
    3. Missing Skills
    4. Suggestions to improve match
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": prompt},
            {
                "role": "user",
                "content": f"""
                Resume:
                {resume_text}

                Job Description:
                {job_text}
                """
            }
        ]
    )

    return response.choices[0].message.content

# 🔹 Function: Format output
def format_output(result):
    print("\n" + "="*50)
    print("📄 AI RESUME ANALYSIS")
    print("="*50 + "\n")

    print(result)

    print("\n" + "="*50)


# 🔹 Main function
def main():
    resume = get_input()

    if not resume:
        return

    job = get_job_description()

    if not job:
        print("❌ job.txt file not found or empty.")
        return

    result = call_llm(resume, job)
    
    if not result:
        return

    format_output(result)


# 🔹 Run app
main()