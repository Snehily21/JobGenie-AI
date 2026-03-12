# 🚀 JobGenie AI

<p align="center">
<img src="https://img.shields.io/badge/AI-Job%20Matching-blue?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Python-FastAPI-green?style=for-the-badge"/>
<img src="https://img.shields.io/badge/LLM-Powered-orange?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Frontend-Next.js-black?style=for-the-badge"/>
</p>

<p align="center">
AI-powered platform that analyzes resumes, discovers relevant jobs, detects missing skills, and generates recruiter outreach messages.
</p>

---

# 🧠 Core Capabilities

• Resume Skill Extraction  
• AI Job Matching  
• Missing Skill Detection  
• Match Explanation  
• Resume Tailoring  
• Recruiter Discovery  

---

# 🖼 Demo

<p align="center">
<img src="./assets/ui.png" width="850"/>
</p>

---

# 🏗 Architecture

<p align="center">
<img src="./assets/architecture.png" width="850"/>
</p>

---

# ⚙️ System Workflow
Resume Upload ↓ Resume Parsing ↓ Skill Extraction + Role Detection ↓ Role Variant Expansion ↓ Job Search API ↓ Skill Matching Engine ↓ AI Analysis ├ Missing Skills ├ Match Explanation └ Resume Tailoring ↓ Top Job Recommendations

---

# 🛠 Tech Stack

## Backend

<p>
<img src="https://skillicons.dev/icons?i=python,fastapi,docker,aws"/>
</p>

Python  
FastAPI  
OpenAI API  
SerpAPI  
Async Processing  

---

## Frontend

<p>
<img src="https://skillicons.dev/icons?i=nextjs,react,tailwind"/>
</p>

Next.js  
React  
TailwindCSS  

---

## AI / ML

<p>
<img src="https://img.shields.io/badge/OpenAI-LLM-blue"/>
<img src="https://img.shields.io/badge/RAG-Retrieval%20Augmented%20Generation-purple"/>
<img src="https://img.shields.io/badge/Semantic%20Search-AI-green"/>
</p>

Large Language Models  
Resume Skill Extraction  
Job Description Matching  
AI Resume Optimization  

---

# 📂 Project Structure

jobgenie-ai
backend ├ main.py ├ services │   ├ resume_parser.py │   ├ skill_extractor.py │   ├ job_search.py │   ├ skill_matcher.py │   ├ recruiter_finder.py │   ├ missing_skills.py │   ├ match_explainer.py │   ├ resume_tailor.py │   └ role_variants.py
frontend └ Next.js application

---

# 🚀 Running the Project

## Clone Repository

git clone https://github.com/Snehil21/jobgenie-ai
cd jobgenie-ai

#Backend Setup

pip install -r requirements.txt
uvicorn main:app --reload
Backend will run at:
Copy code

http://127.0.0.1:8000
#Frontend Setup

cd frontend
npm install
npm run dev

#Frontend will run at:
http://localhost:3000
🔌 API Endpoint
Run AI Job Hunter
Copy code

#POST /run-ai-job-hunter

#Upload a resume and receive:
• Extracted Skills
• Detected Role
• Top Job Matches
• Missing Skills
• Match Explanation
• Recruiter Links
• Resume Optimization Insights

#📈 Future Improvements
• spaCy based skill extraction
• Embedding based skill matching using sentence-transformers
• FAISS vector similarity search
• Resume scoring system
• Learning path generation for missing skills
• Full SaaS platform deployment


#⚠️ Note
This repository contains the demonstration version of JobGenie AI.
The full platform is being developed into a production-grade AI SaaS system.


#👨‍💻 Author
Snehil Yadav
Machine Learning Engineer focused on:
• Generative AI
• RAG Systems
• AI Agents
• Production AI Applications


#GitHub
https://github.com/Snehil21⁠�
#⭐ If you found this project useful, consider giving it a star!
