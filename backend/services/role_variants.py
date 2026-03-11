from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI()

def generate_role_variants(role):

    prompt = f"""
Generate 5 similar job titles for this role.

Role:
{role}

Example output:
["Machine Learning Engineer","AI Engineer","ML Engineer"]

Return JSON list only.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"You generate similar job titles."},
            {"role":"user","content":prompt}
        ]
    )

    result = response.choices[0].message.content.strip()

    result = result.replace("```json","").replace("```","")

    roles = json.loads(result)

    return roles