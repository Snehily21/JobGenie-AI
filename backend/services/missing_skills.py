from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI()

def find_missing_skills(candidate_skills, job_description):

    prompt = f"""
Candidate skills:
{candidate_skills}

Job description:
{job_description}

Identify important technical skills missing from the candidate.

Return JSON list.

Example:
["TensorFlow","Kubernetes","Model Deployment"]
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You analyze skill gaps."},
            {"role":"user","content":prompt}
        ]
    )

    result = response.choices[0].message.content.strip()

    result = result.replace("```json","").replace("```","")

    return json.loads(result)