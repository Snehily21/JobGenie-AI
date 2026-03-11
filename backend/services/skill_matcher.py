from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
import re

client = OpenAI()

def match_skills(resume_skills, job_description):

    prompt = f"""
Compare the resume skills with the required skills in the job description.

Return ONLY a number representing the match percentage.

Example output:
65

Resume skills:
{resume_skills}

Job description:
{job_description}
"""

    response = client.responses.create(
        model="gpt-4o-mini",
        input=prompt
    )

    text = response.output_text.strip()

    # Extract number
    match = re.search(r"\d+", text)

    if match:
        return int(match.group())

    return 0