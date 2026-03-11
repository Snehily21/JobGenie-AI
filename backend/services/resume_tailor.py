from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

def tailor_resume(resume_text, job_description):

    prompt = f"""
Rewrite the candidate resume summary so it matches the job description.

Resume:
{resume_text}

Job description:
{job_description}

Return only a short improved summary.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You improve resumes for job applications."},
            {"role":"user","content":prompt}
        ]
    )

    return response.choices[0].message.content.strip()