import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

class ChartGenerator:
    @staticmethod
    def plot_score_comparison(ranked_candidates):
        df = pd.DataFrame(ranked_candidates)
        fig = px.bar(
            df, 
            x="name", 
            y="overall_score", 
            color="overall_score",
            title="Candidate Score Comparison",
            labels={"overall_score": "Overall Score (%)", "name": "Candidate"},
            color_continuous_scale="RdYlGn"
        )
        return fig

    @staticmethod
    def plot_skill_distribution(ranked_candidates):
        all_skills = []
        for cand in ranked_candidates:
            all_skills.extend(cand['candidate_data']['skills'])
        
        skill_counts = pd.Series(all_skills).value_counts().reset_index()
        skill_counts.columns = ['Skill', 'Count']
        
        fig = px.pie(
            skill_counts.head(10), 
            values='Count', 
            names='Skill', 
            title='Top 10 Skills Among Candidates'
        )
        return fig

    @staticmethod
    def plot_radar_chart(candidate):
        categories = ['Skill Match', 'Experience', 'Education', 'Semantic']
        values = [
            candidate['skill_score'],
            candidate['experience_score'],
            candidate['education_score'],
            candidate['semantic_score']
        ]
        
        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name=candidate['name']
        ))
        
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            title=f"Performance Radar: {candidate['name']}"
        )
        return fig
