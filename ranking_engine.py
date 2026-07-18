from constants import WEIGHTS, get_grade

class RankingEngine:
    def __init__(self, jd_data, candidates_data):
        self.jd_data = jd_data
        self.candidates_data = candidates_data

    def rank_candidates(self, similarities):
        ranked_list = []
        
        for i, candidate in enumerate(self.candidates_data):
            # 1. Skill Match Score (0-100)
            jd_skills = set(self.jd_data['required_skills'])
            cand_skills = set(candidate['skills'])
            
            if jd_skills:
                skill_match_count = len(jd_skills.intersection(cand_skills))
                skill_score = (skill_match_count / len(jd_skills)) * 100
            else:
                skill_score = 100 if cand_skills else 50
                
            # 2. Experience Score (0-100)
            req_exp = self.jd_data['min_experience']
            cand_exp = candidate['experience_years']
            if req_exp == 0:
                exp_score = 100
            else:
                exp_score = min(100, (cand_exp / req_exp) * 100)
                
            # 3. Education Score (0-100)
            # Simple check: if any JD education degree is in candidate's education
            jd_edu = set([e.lower() for e in self.jd_data['education']])
            cand_edu = set([e.lower() for e in candidate['education']])
            if not jd_edu:
                edu_score = 100
            else:
                edu_score = 100 if jd_edu.intersection(cand_edu) else 50
                
            # 4. Semantic Similarity (from VectorStore)
            semantic_score = similarities[i]
            
            # Weighted Overall Score
            # We distribute the 100% weights slightly differently to include semantic match
            # Let's adjust weights: Skills 35%, Experience 25%, Education 10%, Semantic 30%
            overall_score = (
                skill_score * 0.35 +
                exp_score * 0.25 +
                edu_score * 0.10 +
                semantic_score * 0.30
            )
            
            grade, color = get_grade(overall_score)
            
            # Identify Missing Skills
            missing_skills = list(jd_skills - cand_skills)
            
            ranked_list.append({
                "name": candidate['name'],
                "email": candidate['email'],
                "overall_score": round(overall_score, 2),
                "skill_score": round(skill_score, 2),
                "experience_score": round(exp_score, 2),
                "education_score": round(edu_score, 2),
                "semantic_score": round(semantic_score, 2),
                "grade": grade,
                "color": color,
                "missing_skills": missing_skills,
                "candidate_data": candidate
            })
            
        # Sort by overall score
        ranked_list.sort(key=lambda x: x['overall_score'], reverse=True)
        
        # Add Rank
        for i, cand in enumerate(ranked_list):
            cand['rank'] = i + 1
            
        return ranked_list
