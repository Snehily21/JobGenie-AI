def find_recruiter(company):
    return f"https://www.linkedin.com/search/results/people/?keywords=recruiter%20{company}"


def recruiter_message(company, job_title, skills):

    important_skills = ", ".join(skills[:3]) if skills else "relevant skills"

    return f"""
Hi,

I noticed the {job_title} position at {company}.
My experience with {important_skills} aligns well with the requirements.

Would love to connect and learn more about this role.

Best regards
"""