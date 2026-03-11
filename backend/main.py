from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, UploadFile, File
import shutil
import os

from services.resume_parser import parse_resume
from services.skill_extractor import extract_skills
from services.job_search import search_jobs
from services.skill_matcher import match_skills
from services.recruiter_finder import find_recruiter, recruiter_message
from services.role_variants import generate_role_variants

from services.missing_skills import find_missing_skills
from services.match_explainer import explain_match
from services.resume_tailor import tailor_resume

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
async def root():
    return {"message": "AI Job Hunter API is running"}


@app.post("/run-ai-job-hunter")
async def run_job_hunter(file: UploadFile = File(...)):

    os.makedirs("uploads", exist_ok=True)

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # STEP 1 — Parse resume
    resume_text = parse_resume(file_path)

    # STEP 2 — Extract skills + job role
    skills, job_title = extract_skills(resume_text)

    # STEP 3 — Generate role variants
    role_variants = generate_role_variants(job_title)
    role_variants.append(job_title)

    # STEP 4 — Search jobs
    jobs = []

    for role in role_variants:

        found_jobs = search_jobs(role)

        jobs.extend(found_jobs)

    # STEP 5 — Remove duplicate jobs
    unique_jobs = []
    seen = set()

    for job in jobs:

        key = (job.get("company"), job.get("title"))

        if key not in seen:
            unique_jobs.append(job)
            seen.add(key)

    jobs = unique_jobs

    results = []

    # STEP 6 — Skill matching + AI analysis
    for job in jobs:

        jd = job.get("job_description", "")

        match_score = match_skills(skills, jd)

        if match_score >= 50:

            recruiter = find_recruiter(job["company"])

            message = recruiter_message(
                job["company"],
                job["title"],
                skills
            )

            # AI Features
            missing_skills = find_missing_skills(skills, jd)

            explanation = explain_match(skills, jd)

            tailored_resume = tailor_resume(resume_text, jd)

            results.append({

                "company": job["company"],

                "job": job["title"],

                "location": job["location"],

                "match_score": match_score,

                "match_explanation": explanation,

                "missing_skills": missing_skills,

                "tailored_resume_summary": tailored_resume,

                "recruiter_search": recruiter,

                "message": message

            })

    # STEP 7 — Sort by best match
    results = sorted(results, key=lambda x: x["match_score"], reverse=True)

    # STEP 8 — Keep only top 5 jobs
    results = results[:5]

    return {

        "role_detected": job_title,

        "skills": skills,

        "jobs_found": len(jobs),

        "top_matches": len(results),

        "jobs": results
    }