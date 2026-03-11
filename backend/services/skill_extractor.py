from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI()


def extract_skills(resume_text):

    prompt = f"""
Extract technical skills and best job title from this resume.

Return JSON ONLY.

Example:
[{{"job_title": "Machine Learning Engineer",
"skills": ["Python","FastAPI","Docker"]}}]

Resume:
{resume_text}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You extract job skills from resumes."},
            {"role": "user", "content": prompt}
        ]
    )

    result = response.choices[0].message.content.strip()

    result = result.replace("```json", "").replace("```", "")

    result_text = json.loads(result)

    skills = result_text[0]["skills"]
    job_title = result_text[0]["job_title"]

    return skills, job_title