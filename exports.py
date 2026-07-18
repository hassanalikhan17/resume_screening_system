import pandas as pd
import os
from fpdf import FPDF
from constants import REPORTS_DIR

class ExportManager:
    @staticmethod
    def to_csv(ranked_candidates):
        df = pd.DataFrame(ranked_candidates)
        # Flatten nested candidate_data for CSV
        df_flat = df.drop(columns=['candidate_data', 'missing_skills'])
        path = os.path.join(REPORTS_DIR, "ranking_report.csv")
        df_flat.to_csv(path, index=False)
        return path

    @staticmethod
    def to_excel(ranked_candidates):
        df = pd.DataFrame(ranked_candidates)
        df_flat = df.drop(columns=['candidate_data', 'missing_skills'])
        path = os.path.join(REPORTS_DIR, "ranking_report.xlsx")
        df_flat.to_excel(path, index=False)
        return path

    @staticmethod
    def generate_pdf_report(ranked_candidates):
        path = os.path.join(REPORTS_DIR, "ranking_summary.pdf")
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(200, 10, txt="ATS Ranking Summary Report", ln=True, align='C')
        pdf.ln(10)
        
        pdf.set_font("Arial", 'B', 12)
        pdf.cell(10, 10, "Rank", 1)
        pdf.cell(60, 10, "Name", 1)
        pdf.cell(40, 10, "Score (%)", 1)
        pdf.cell(40, 10, "Grade", 1)
        pdf.cell(40, 10, "Email", 1)
        pdf.ln()
        
        pdf.set_font("Arial", '', 10)
        for cand in ranked_candidates:
            pdf.cell(10, 10, str(cand['rank']), 1)
            pdf.cell(60, 10, cand['name'][:30], 1)
            pdf.cell(40, 10, str(cand['overall_score']), 1)
            pdf.cell(40, 10, cand['grade'].split(' ')[0], 1)
            pdf.cell(40, 10, cand['email'][:25], 1)
            pdf.ln()
            
        pdf.output(path)
        return path
