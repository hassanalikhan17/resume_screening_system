import re
from constants import ALL_SKILLS
from utils import clean_text, parse_experience_years

class JDParser:
    def __init__(self, text):
        self.raw_text = text
        self.cleaned_text = clean_text(text)

    def parse(self):
        return {
            "required_skills": self.extract_required_skills(),
            "min_experience": self.extract_min_experience(),
            "education": self.extract_required_education(),
            "raw_text": self.raw_text
        }

    def extract_required_skills(self):
        found_skills = []
        for skill in ALL_SKILLS:
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            if re.search(pattern, self.cleaned_text):
                found_skills.append(skill)
        return list(set(found_skills))

    def extract_min_experience(self):
        return parse_experience_years(self.raw_text)

    def extract_required_education(self):
        degrees = ["B.S", "B.Tech", "M.S", "M.Tech", "PhD", "Bachelor", "Master", "Degree"]
        found = []
        for degree in degrees:
            if degree.lower() in self.cleaned_text:
                found.append(degree)
        return found
