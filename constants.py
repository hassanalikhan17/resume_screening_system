import os

# Application Constants
APP_TITLE = "AI-Powered Resume Screening & Candidate Ranking System"
APP_SUBTITLE = "Intelligent Applicant Tracking System (ATS)"

# File Paths
UPLOAD_DIR = "uploads"
GENERATED_CVS_DIR = "generated_cvs"
REPORTS_DIR = "reports"
ASSETS_DIR = "assets"

# AI Model Constants
GROQ_MODEL = "llama-3.1-8b-instant"

# Scoring Weights
WEIGHTS = {
    "skill_match": 0.35,
    "experience": 0.30,
    "education": 0.15,
    "certifications": 0.10,
    "projects": 0.10
}

# Skill Categories
SKILL_CATEGORIES = {
    "Programming": ["Python", "Java", "JavaScript", "TypeScript", "C", "C++", "C#", "Go", "Rust", "PHP", "Kotlin", "Swift"],
    "Web": ["HTML", "CSS", "Bootstrap", "Tailwind", "React", "Angular", "Vue", "Node.js", "Express", "FastAPI", "Flask", "Django", "Spring Boot"],
    "AI / ML": ["Machine Learning", "Deep Learning", "NLP", "Computer Vision", "TensorFlow", "PyTorch", "Scikit-learn", "OpenCV", "LLM", "Prompt Engineering", "RAG", "Hugging Face"],
    "Cloud": ["AWS", "Azure", "GCP", "Docker", "Kubernetes"],
    "Database": ["SQL", "MySQL", "PostgreSQL", "MongoDB", "SQLite", "Redis", "Firebase"],
    "DevOps": ["Git", "GitHub", "Jenkins", "Terraform", "CI/CD"],
    "Testing": ["Selenium", "Appium", "Postman"],
    "Others": ["OCR", "Cyber Security", "Linux", "REST API", "GraphQL", "OpenAI", "Groq"]
}

# All Skills Flattened
ALL_SKILLS = [skill for sublist in SKILL_CATEGORIES.values() for skill in sublist]

# Grading Logic
def get_grade(score):
    if score >= 80:
        return "A (Excellent)", "#28a745"  # Green
    elif score >= 60:
        return "B (Good)", "#ffc107"  # Yellow
    else:
        return "C (Needs Improvement)", "#dc3545"  # Red
