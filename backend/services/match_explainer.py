from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI()

def explain_match(skills, job_description):

    prompt = f"""
Candidate skills:
{skills}

Job description:
{job_description}

Explain why the candidate matches this job.

Return JSON list.

Example:
[
"Python aligns with backend ML development",
"FastAPI useful for model APIs",
"Docker experience helps with deployment"
]
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You explain job skill matches."},
            {"role":"user","content":prompt}
        ]
    )

    result = response.choices[0].message.content.strip()

    result = result.replace("```json","").replace("```","")

    return json.loads(result)