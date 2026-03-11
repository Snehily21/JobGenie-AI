from serpapi import GoogleSearch
import os


def search_jobs(role):

    jobs = []

    params = {
        "engine": "google_jobs",
        "q": role,
        "location": "India",
        "hl": "en",
        "api_key": os.getenv("SERP_API_KEY")
    }

    search = GoogleSearch(params)

    results = search.get_dict()

    if "jobs_results" in results:

        for job in results["jobs_results"][:5]:

            job_link = None

            if job.get("related_links"):
                job_link = job["related_links"][0].get("link")

            jobs.append({
                "title": job.get("title"),
                "company": job.get("company_name"),
                "job_description": job.get("description", ""),
                "location": job.get("location"),
                "link": job_link
            })

    return jobs