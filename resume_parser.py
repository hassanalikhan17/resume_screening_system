import re
import json
from constants import ALL_SKILLS, SKILL_CATEGORIES
from utils import clean_text, parse_experience_years

class ResumeParser:
    def __init__(self, text):
        self.raw_text = text
        self.cleaned_text = clean_text(text)
        
    def parse(self):
        """Main parsing logic."""
        data = {
            "name": self.extract_name(),
            "email": self.extract_email(),
            "phone": self.extract_phone(),
            "links": self.extract_links(),
            "skills": self.extract_skills(),
            "education": self.extract_education(),
            "experience_years": self.extract_experience_years(),
            "summary": self.extract_summary(),
            "raw_text": self.raw_text
        }
        return data

    def extract_name(self):
        """Simple name extraction (usually first line or near start)."""
        lines = self.raw_text.strip().split('\n')
        if lines:
            # Clean first non-empty line
            for line in lines:
                if line.strip():
                    return line.strip()[:50]
        return "Unknown Candidate"

    def extract_email(self):
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        match = re.search(pattern, self.raw_text)
        return match.group(0) if match else "N/A"

    def extract_phone(self):
        pattern = r'\+?\d[\d\-\(\)\s]{8,}\d'
        match = re.search(pattern, self.raw_text)
        return match.group(0) if match else "N/A"

    def extract_links(self):
        links = {
            "linkedin": "N/A",
            "github": "N/A",
            "portfolio": "N/A"
        }
        li_match = re.search(r'linkedin\.com/in/[\w\-]+', self.raw_text)
        if li_match: links["linkedin"] = li_match.group(0)
        
        gh_match = re.search(r'github\.com/[\w\-]+', self.raw_text)
        if gh_match: links["github"] = gh_match.group(0)
        
        return links

    def extract_skills(self):
        found_skills = []
        for skill in ALL_SKILLS:
            # Use word boundaries for exact matching
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, self.cleaned_text):
                found_skills.append(skill)
        return list(set(found_skills))

    def extract_education(self):
        degrees = ["B.S", "B.Tech", "M.S", "M.Tech", "PhD", "Bachelor", "Master", "Degree", "B.E", "BCA", "MCA"]
        found = []
        for degree in degrees:
            if degree.lower() in self.cleaned_text:
                found.append(degree)
        return found if found else ["Not Specified"]

    def extract_experience_years(self):
        return parse_experience_years(self.raw_text)

    def extract_summary(self):
        # Very basic summary extraction - look for "Summary" or "Profile" sections
        pattern = r'(summary|profile|about me)(.*?)(experience|skills|education|$)'
        match = re.search(pattern, self.cleaned_text, re.DOTALL)
        if match:
            return match.group(2).strip()[:300]
        return self.cleaned_text[:200] + "..."
