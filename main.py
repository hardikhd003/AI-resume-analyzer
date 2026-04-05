from fastapi import FastAPI, File, UploadFile
import pdfplumber
import shutil
import re
from fastapi import Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/",response_class=HTMLResponse)
async def home():
   with open("templates/index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.post("/upload/")
async def upload_resume(
    file: UploadFile = File(...),
    job_role: str = Form(...)
):

    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are allowed"}

    file_path = f"temp_{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text
    extracted_text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            extracted_text += page.extract_text() or ""

    extracted_text_lower = extracted_text.lower()

    # Skill list (we can expand later)
    skills = [
        "python", "java", "c++", "javascript",
        "react", "node", "sql", "machine learning",
        "data analysis", "html", "css"
    ]

    found_skills = []
    for skill in skills:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, extracted_text_lower):
           found_skills.append(skill)

# Special handling for C++
    if "c++" in extracted_text_lower or "c +" in extracted_text_lower:
        if "c++" not in found_skills:
           found_skills.append("c++")

    job_roles = {
        "software engineer": ["python", "java", "c++", "data structures", "algorithms"],
        "web developer": ["html", "css", "javascript", "react", "node"],
        "data analyst": ["python", "sql", "data analysis", "excel", "statistics"]
    }

    selected_role = job_role.lower()

    if selected_role not in job_roles:
      return {"error": "Invalid job role"}

    required_skills = job_roles[selected_role]
   

    matched = []
    missing = []

    for skill in required_skills:
       if skill in found_skills:
        matched.append(skill)
       else:
        missing.append(skill)

    match_percentage = int((len(matched) / len(required_skills)) * 100)



    # ---- SCORING SYSTEM ----

    score = 0
    
    # ---- BREAKDOWN SCORING ----

# 1. Skills Score (out of 100)
    skills_score = min(len(found_skills) * 20, 100)

# 2. Experience Score (out of 100)
    experience_score = 0

    if "experience" in extracted_text_lower:
      experience_score += 50

    if "project" in extracted_text_lower:
      experience_score += 50

# 3. Content Score (out of 100)
    content_score = 0

# Action words
    good_words = ["developed", "built", "designed", "implemented"]
    if any(word in extracted_text_lower for word in good_words):
     content_score += 40

# Length
    if len(extracted_text) > 300:
     content_score += 30

# Structure
    if "education" in extracted_text_lower:
     content_score += 30

# 1. Skills score (max 50)
    score += min(len(found_skills) * 10, 50)

# 2. Section checks (each 10 marks)
    if "education" in extracted_text_lower:
        score += 10

    if "project" in extracted_text_lower:
        score += 10

    if "experience" in extracted_text_lower:
        score += 10

# 3. Bonus for good keywords
    good_words = ["developed", "built", "designed", "implemented"]

    for word in good_words:
        if word in extracted_text_lower:
           score += 5
           break  # only once

    # ---- SUGGESTIONS SYSTEM ----

  
 
    suggestions = []

# 1. Skills suggestion (SMART)
    if len(found_skills) < 3:
      suggestions.append(f"Add more technical skills relevant to {selected_role}")

# Missing skills based suggestion
    if missing:
      suggestions.append(f"Consider learning: {', '.join(missing[:3])}")

# 2. Missing sections (SMART)
    if "project" not in extracted_text_lower:
      suggestions.append("Add 2-3 strong projects with description and tech stack")

    if "experience" not in extracted_text_lower:
      suggestions.append("Include internships or work experience, even small ones")

    if "education" not in extracted_text_lower:
      suggestions.append("Add proper education details (degree, college, year)")

# 3. Action words (SMART)
    good_words = ["developed", "built", "designed", "implemented"]

    if not any(word in extracted_text_lower for word in good_words):
      suggestions.append("Use action words like 'developed', 'built', 'implemented' to improve impact")

# 4. Resume strength suggestion
    if score < 50:
      suggestions.append("Your resume is weak. Improve structure, skills, and project details")

    elif score < 75:
      suggestions.append("Your resume is decent but can be improved with better content and keywords")

    else:
      suggestions.append("Great resume! Just fine-tune it for specific job roles")

# 5. Length check
    if len(extracted_text) < 300:
      suggestions.append("Resume content is too short. Add more details about your work and projects")
      
      
    # ---- AI-LIKE FEEDBACK ----

    if score < 50:
      ai_feedback = (
        "Your resume is weak and needs significant improvement. "
        "Focus on adding relevant skills, strong projects, and better structure."
    )

    elif score < 75:
      ai_feedback = (
        "Your resume is decent but can be improved. "
        "Try adding more impactful projects, relevant skills, and better formatting."
    )

    else:
      ai_feedback = (
        "Your resume is strong! Just fine-tune it according to the job role "
        "and add more measurable achievements."
    )

# Extra customization based on missing skills
    if missing:
      ai_feedback += f" Also consider improving skills like {', '.join(missing[:2])}."  

    return {
     "filename": file.filename,
     "skills_found": found_skills,
     "total_skills_found": len(found_skills),
     "resume_score": score,
     "suggestions": suggestions,
     "job_role": selected_role,
     "match_percentage": match_percentage,
     "missing_skills": missing,
     "skills_score": skills_score,
     "experience_score": experience_score,
     "content_score": content_score,
     "ai_feedback": ai_feedback,
} 




#uvicorn main:app --reload