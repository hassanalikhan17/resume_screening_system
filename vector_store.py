from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

class VectorStore:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words='english')

    def calculate_similarity(self, jd_text, resumes_text_list):
        """Calculate cosine similarity between JD and a list of resumes."""
        if not resumes_text_list:
            return []
        
        all_texts = [jd_text] + resumes_text_list
        tfidf_matrix = self.vectorizer.fit_transform(all_texts)
        
        # First row is JD, rest are resumes
        jd_vector = tfidf_matrix[0:1]
        resume_vectors = tfidf_matrix[1:]
        
        similarities = cosine_similarity(jd_vector, resume_vectors).flatten()
        return [round(float(sim) * 100, 2) for sim in similarities]
