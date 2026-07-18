import streamlit as st
import os
import pandas as pd
from pathlib import Path
from constants import APP_TITLE, APP_SUBTITLE, UPLOAD_DIR, REPORTS_DIR
from utils import ensure_directories, extract_text_from_pdf
from resume_parser import ResumeParser
from jd_parser import JDParser
from vector_store import VectorStore
from ranking_engine import RankingEngine
from chatbot import AIChatbot
from cv_generator import CVGenerator
from charts import ChartGenerator
from exports import ExportManager

# Page Configuration
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
    }
    .card {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 1rem;
    }
    .metric-card {
        text-align: center;
        padding: 1rem;
        border-radius: 8px;
        background: linear-gradient(135deg, #6e8efb, #a777e3);
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

def main():
    ensure_directories()
    
    # Initialize Session State
    if 'ranked_results' not in st.session_state:
        st.session_state.ranked_results = None
    if 'jd_data' not in st.session_state:
        st.session_state.jd_data = None
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = None

    # --- SIDEBAR ---
    with st.sidebar:
        st.title("⚙️ Control Panel")
        
        # API Key
        api_key = st.text_input("Groq API Key", type="password", help="Required for AI Chatbot")
        if api_key and not st.session_state.chatbot:
            st.session_state.chatbot = AIChatbot(api_key)
            
        st.divider()
        
        # JD Input
        st.subheader("📝 Job Description")
        jd_method = st.radio("Input Method", ["Paste Text", "Upload PDF"])
        jd_text = ""
        if jd_method == "Paste Text":
            jd_text = st.text_area("Paste JD here...", height=200)
        else:
            jd_file = st.file_uploader("Upload JD PDF", type=["pdf"])
            if jd_file:
                with open(os.path.join(UPLOAD_DIR, "temp_jd.pdf"), "wb") as f:
                    f.write(jd_file.getbuffer())
                jd_text = extract_text_from_pdf(os.path.join(UPLOAD_DIR, "temp_jd.pdf"))

        st.divider()
        
        # Resume Upload
        st.subheader("📄 Upload Resumes")
        resume_files = st.file_uploader("Choose PDF files", type=["pdf"], accept_multiple_files=True)
        
        st.divider()
        
        # Actions
        if st.button("🚀 Analyze & Rank"):
            if not jd_text:
                st.error("Please provide a Job Description!")
            elif not resume_files:
                st.error("Please upload at least one resume!")
            else:
                process_data(jd_text, resume_files)

        st.divider()
        
        # Sample CVs
        if st.button("📂 Generate Sample CVs"):
            paths = CVGenerator.generate_sample_cvs()
            st.success(f"Generated {len(paths)} sample CVs in 'generated_cvs' folder.")
            for p in paths:
                with open(p, "rb") as f:
                    st.download_button(f"Download {os.path.basename(p)}", f, file_name=os.path.basename(p))

    # --- MAIN CONTENT ---
    st.title(f"🚀 {APP_TITLE}")
    st.markdown(f"**{APP_SUBTITLE}**")
    
    if st.session_state.ranked_results:
        render_dashboard()
    else:
        render_welcome()

def process_data(jd_text, resume_files):
    with st.spinner("🔄 Processing Resumes..."):
        # 1. Parse JD
        jd_parser = JDParser(jd_text)
        jd_data = jd_parser.parse()
        st.session_state.jd_data = jd_data
        
        # 2. Parse Resumes
        candidates_data = []
        resumes_raw_text = []
        
        progress_bar = st.progress(0)
        for i, file in enumerate(resume_files):
            file_path = os.path.join(UPLOAD_DIR, file.name)
            with open(file_path, "wb") as f:
                f.write(file.getbuffer())
            
            text = extract_text_from_pdf(file_path)
            if text:
                parser = ResumeParser(text)
                data = parser.parse()
                candidates_data.append(data)
                resumes_raw_text.append(text)
            
            progress_bar.progress((i + 1) / len(resume_files))
            
        # 3. Vector Similarity
        vs = VectorStore()
        similarities = vs.calculate_similarity(jd_text, resumes_raw_text)
        
        # 4. Ranking
        engine = RankingEngine(jd_data, candidates_data)
        st.session_state.ranked_results = engine.rank_candidates(similarities)
        
        st.success(f"✅ Successfully analyzed {len(candidates_data)} resumes!")

def render_welcome():
    st.info("👋 Welcome! Please upload Job Description and Resumes in the sidebar to begin analysis.")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### 1. Upload\nMultiple PDF resumes supported.")
    with col2:
        st.markdown("### 2. Analyze\nAI-powered parsing and ranking.")
    with col3:
        st.markdown("### 3. Rank\nGet intelligent candidate scores.")

def render_dashboard():
    tabs = st.tabs(["📊 Dashboard", "🏆 Rankings", "👤 Candidate Profiles", "📈 Analytics", "🤖 AI Chatbot"])
    
    results = st.session_state.ranked_results
    jd_data = st.session_state.jd_data

    # --- TAB 1: DASHBOARD ---
    with tabs[0]:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Resumes", len(results))
        col2.metric("Top Score", f"{results[0]['overall_score']}%")
        col3.metric("Avg Score", f"{round(sum(c['overall_score'] for c in results)/len(results), 1)}%")
        col4.metric("JD Skills Found", len(jd_data['required_skills']))
        
        st.subheader("Top Candidates")
        for cand in results[:3]:
            with st.expander(f"Rank #{cand['rank']}: {cand['name']} - {cand['overall_score']}%"):
                st.write(f"**Email:** {cand['email']}")
                st.write(f"**Skills:** {', '.join(cand['candidate_data']['skills'])}")
                st.write(f"**Grade:** {cand['grade']}")

    # --- TAB 2: RANKINGS ---
    with tabs[1]:
        st.subheader("Complete Candidate Ranking")
        df_display = pd.DataFrame(results).drop(columns=['candidate_data', 'missing_skills'])
        st.dataframe(df_display, use_container_width=True)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            csv_path = ExportManager.to_csv(results)
            with open(csv_path, "rb") as f:
                st.download_button("📥 Download CSV", f, "ranking_report.csv")
        with col2:
            excel_path = ExportManager.to_excel(results)
            with open(excel_path, "rb") as f:
                st.download_button("📥 Download Excel", f, "ranking_report.xlsx")
        with col3:
            pdf_path = ExportManager.generate_pdf_report(results)
            with open(pdf_path, "rb") as f:
                st.download_button("📥 Download PDF Report", f, "ranking_summary.pdf")

    # --- TAB 3: PROFILES ---
    with tabs[2]:
        selected_name = st.selectbox("Select Candidate", [c['name'] for c in results])
        cand = next(c for c in results if c['name'] == selected_name)
        
        col_a, col_b = st.columns([1, 2])
        with col_a:
            st.image("https://via.placeholder.com/150", caption=cand['name'])
            st.markdown(f"### Score: {cand['overall_score']}%")
            st.markdown(f"**Grade:** {cand['grade']}")
            st.markdown(f"**Rank:** {cand['rank']}")
        
        with col_b:
            st.subheader("Contact Details")
            st.write(f"📧 {cand['email']}")
            st.write(f"📞 {cand['candidate_data']['phone']}")
            st.write(f"🔗 [LinkedIn]({cand['candidate_data']['links']['linkedin']}) | [GitHub]({cand['candidate_data']['links']['github']})")
            
            st.subheader("Skills & Experience")
            st.write(f"**Experience:** {cand['candidate_data']['experience_years']} years")
            st.write(f"**Skills:** {', '.join(cand['candidate_data']['skills'])}")
            
            st.subheader("Analysis")
            st.success(f"**Strengths:** Matches {cand['skill_score']}% of required skills.")
            if cand['missing_skills']:
                st.warning(f"**Missing Skills:** {', '.join(cand['missing_skills'])}")
            else:
                st.success("**Missing Skills:** None! Perfect skill match.")

    # --- TAB 4: ANALYTICS ---
    with tabs[3]:
        col_x, col_y = st.columns(2)
        with col_x:
            st.plotly_chart(ChartGenerator.plot_score_comparison(results), use_container_width=True)
        with col_y:
            st.plotly_chart(ChartGenerator.plot_skill_distribution(results), use_container_width=True)
        
        st.plotly_chart(ChartGenerator.plot_radar_chart(results[0]), use_container_width=True)

    # --- TAB 5: CHATBOT ---
    with tabs[4]:
        st.subheader("💬 AI HR Assistant")
        if st.session_state.chatbot:
            # Create a summary for the chatbot
            summary = "\n".join([f"Name: {c['name']}, Score: {c['overall_score']}%, Skills: {', '.join(c['candidate_data']['skills'])}, Exp: {c['candidate_data']['experience_years']}yrs" for c in results])
            
            chat_container = st.container(height=400)
            for msg in st.session_state.chatbot.history:
                with chat_container.chat_message(msg["role"]):
                    st.write(msg["content"])
            
            query = st.chat_input("Ask me about the candidates...")
            if query:
                with chat_container.chat_message("user"):
                    st.write(query)
                with chat_container.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        response = st.session_state.chatbot.get_response(query, summary)
                        st.write(response)
        else:
            st.warning("Please provide a Groq API Key in the sidebar to use the AI Chatbot.")

if __name__ == "__main__":
    main()
