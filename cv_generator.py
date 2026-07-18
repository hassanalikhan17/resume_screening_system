from fpdf import FPDF
import os
from constants import GENERATED_CVS_DIR

class CVGenerator:
    @staticmethod
    def generate_sample_cvs():
        """Generate two sample professional resumes as PDFs."""
        os.makedirs(GENERATED_CVS_DIR, exist_ok=True)
        
        cvs = [
            {
                "filename": "Sample_AI_ML_Engineer.pdf",
                "name": "John Doe",
                "role": "AI/ML Engineer",
                "email": "john.doe@example.com",
                "phone": "+1 234 567 890",
                "skills": "Python, TensorFlow, PyTorch, Scikit-learn, NLP, Computer Vision, SQL, AWS, Docker",
                "experience": "Senior AI Engineer at TechCorp (5 years). Developed RAG systems and optimized LLMs.",
                "education": "M.S. in Computer Science, Stanford University"
            },
            {
                "filename": "Sample_Full_Stack_Developer.pdf",
                "name": "Jane Smith",
                "role": "Full Stack Developer",
                "email": "jane.smith@example.com",
                "phone": "+1 987 654 321",
                "skills": "JavaScript, TypeScript, React, Node.js, Express, MongoDB, PostgreSQL, Git, CI/CD",
                "experience": "Full Stack Developer at WebFlow (3 years). Built scalable e-commerce platforms.",
                "education": "B.Tech in Information Technology, MIT"
            }
        ]
        
        paths = []
        for cv in cvs:
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", 'B', 16)
            pdf.cell(200, 10, txt=cv["name"], ln=True, align='C')
            pdf.set_font("Arial", 'I', 12)
            pdf.cell(200, 10, txt=cv["role"], ln=True, align='C')
            
            pdf.ln(10)
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(200, 10, txt="Contact Information", ln=True)
            pdf.set_font("Arial", '', 10)
            pdf.cell(200, 8, txt=f"Email: {cv['email']}", ln=True)
            pdf.cell(200, 8, txt=f"Phone: {cv['phone']}", ln=True)
            
            pdf.ln(5)
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(200, 10, txt="Professional Summary", ln=True)
            pdf.set_font("Arial", '', 10)
            pdf.multi_cell(0, 8, txt=cv["experience"])
            
            pdf.ln(5)
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(200, 10, txt="Skills", ln=True)
            pdf.set_font("Arial", '', 10)
            pdf.multi_cell(0, 8, txt=cv["skills"])
            
            pdf.ln(5)
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(200, 10, txt="Education", ln=True)
            pdf.set_font("Arial", '', 10)
            pdf.cell(200, 8, txt=cv["education"], ln=True)
            
            path = os.path.join(GENERATED_CVS_DIR, cv["filename"])
            pdf.output(path)
            paths.append(path)
            
        return paths
