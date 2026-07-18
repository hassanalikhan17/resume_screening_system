# AI-Powered Resume Screening & Candidate Ranking System

A production-ready, modular Applicant Tracking System (ATS) built with Python and Streamlit. This system leverages NLP, TF-IDF, and Machine Learning to rank candidates against job descriptions with high precision.

## 🚀 Features

- **Multiple PDF Upload:** Batch process resumes simultaneously.
- **Intelligent Parsing:** Extract names, emails, skills, and experience using Regex and Pattern Matching.
- **Semantic Matching:** Uses TF-IDF and Cosine Similarity for deep text analysis.
- **Weighted Ranking Engine:** Scores candidates based on Skills (35%), Experience (25%), Education (10%), and Semantic Match (30%).
- **Interactive Dashboard:** Modern UI with tabs for Rankings, Profiles, Analytics, and AI Chatbot.
- **AI Chatbot:** Integrated with Groq (Llama-3.1-8B) for intelligent HR queries.
- **Data Visualizations:** Plotly charts for score comparison, skill distribution, and radar analysis.
- **Export Options:** Download reports in CSV, Excel, and PDF formats.
- **Sample CV Generator:** Instantly create professional resumes for testing.

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **NLP/ML:** Scikit-learn, TF-IDF, Cosine Similarity
- **PDF Processing:** PyPDF2
- **Data Handling:** Pandas, NumPy
- **Visualizations:** Plotly, Matplotlib
- **AI Engine:** Groq API (Llama-3.1-8B-Instant)
- **Export:** FPDF, Openpyxl

## 📂 Project Structure

```text
resume_screening/
├── app.py              # Main Streamlit application
├── resume_parser.py    # PDF parsing logic
├── jd_parser.py        # Job description parsing logic
├── ranking_engine.py   # Scoring and ranking algorithms
├── vector_store.py     # TF-IDF and similarity calculations
├── chatbot.py          # Groq API integration
├── cv_generator.py     # Sample resume generation
├── charts.py           # Plotly visualization logic
├── exports.py          # CSV/Excel/PDF export logic
├── utils.py            # Utility functions
├── constants.py        # App configuration and weights
├── requirements.txt    # Dependencies
└── README.md           # Documentation
```

## ⚙️ Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd resume_screening
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file or provide the Groq API Key in the application sidebar.

4. **Run the application:**
   ```bash
   streamlit run app.py
   ```

## 📝 Usage

1. **Input Job Description:** Paste the JD or upload a JD PDF in the sidebar.
2. **Upload Resumes:** Select multiple PDF resumes to analyze.
3. **Analyze:** Click "Analyze & Rank" to process.
4. **Explore:** Navigate through tabs to view rankings, detailed profiles, and analytics.
5. **Chat:** Use the AI Chatbot to ask specific questions about the candidate pool.

## ⚖️ License

This project is licensed under the MIT License.
