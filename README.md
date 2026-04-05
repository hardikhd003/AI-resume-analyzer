# 🚀 AI-Powered Resume Analyzer with Job Matching

A smart web application that analyzes resumes, extracts skills, evaluates resume quality, and provides intelligent suggestions based on job roles.

---

## 🔥 Features

- 📄 Resume Parsing (PDF)
- 🧠 Skill Extraction
- 🎯 Job Role Matching
- 📊 Resume Scoring System
- 📈 Breakdown Analysis (Skills, Experience, Content)
- 💡 Smart Suggestions
- 🤖 AI-like Feedback System
- 🎨 Interactive Dashboard with Charts

---

## 🛠️ Tech Stack

- Backend: FastAPI
- Frontend: HTML, CSS, JavaScript
- Visualization: Chart.js
- PDF Processing: pdfplumber

---

## 📸 Screenshots

![Ui](Images/1.png)
![Ui](Images/2.png)
![Ui](Images/3.png)
![Ui](Images/4.png)
![Ui](Images/5.png)


---

## ⚙️ How It Works

1. Upload resume (PDF)
2. Enter job role
3. System extracts text
4. Detects skills & sections
5. Calculates:
   - Resume Score
   - Job Match %
   - Skills Breakdown
6. Generates:
   - Suggestions
   - AI-like Feedback

---

## 🚀 Run Locally

```bash
git clone https://github.com/hardikhd003/ai-resume-analyzer.git
cd ai-resume-analyzer
pip install -r requirements.txt
uvicorn main:app --reload