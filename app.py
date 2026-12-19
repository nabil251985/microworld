import streamlit as st
from html import escape
from analyzer import analyze_resume
from utils import extract_text

st.set_page_config(
    page_title="ResumeMatch",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background-color: #0B1120;
    }

    .block-container {
        max-width: 1200px;
        padding-top: 2rem;
    }

    .hero {
        padding: 35px;
        border-radius: 20px;
        background: linear-gradient(
            135deg, #172554, #312E81
        );
        margin-bottom: 30px;
        border: 1px solid #4338CA;
    }

    .hero h1 {
        font-size: 42px;
        color: white;
        margin: 0;
    }

    .hero p {
        color: #CBD5E1;
        font-size: 17px;
        margin-top: 12px;
    }

    .score-card {
        background: #111827;
        border: 1px solid #334155;
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 20px;
    }

    .score-number {
        font-size: 75px;
        font-weight: 800;
    }

    .keyword {
        display: inline-block;
        padding: 7px 13px;
        margin: 4px;
        border-radius: 20px;
        font-size: 14px;
    }

    .matched {
        background: #064E3B;
        color: #6EE7B7;
        border: 1px solid #059669;
    }

    .missing {
        background: #450A0A;
        color: #FCA5A5;
        border: 1px solid #DC2626;
    }

    div[data-testid="stMetric"] {
        background: #111827;
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #334155;
    }

    .stButton > button {
        background: linear-gradient(
            90deg, #4F46E5, #7C3AED
        );
        color: white;
        border: none;
        border-radius: 12px;
        font-weight: 600;
        min-height: 48px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🎯 ResumeMatch</h1>
    <p>
        Discover how well your resume matches
        your next career opportunity.
    </p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🎯 ResumeMatch")
    st.caption("Resume Intelligence Dashboard")

    st.divider()

    st.subheader("How it works")
    st.markdown("""
    1. Upload your resume.
    2. Paste the job description.
    3. Click Analyze Match.
    4. Review your results.
    """)

    st.divider()

    st.subheader("Scoring method")
    st.write("60% Keyword Coverage")
    st.write("40% Text Similarity")

    st.info(
        "Your resume is processed by the "
        "application without external AI APIs."
    )

    st.caption("Version 1.0.0 | MIT License")

left, right = st.columns(2)

with left:
    st.subheader("📄 Your Resume")

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx", "txt"]
    )

    resume_input = st.text_area(
        "Or paste your resume",
        height=250,
        placeholder="Paste your resume text here..."
    )

with right:
    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste the job description",
        height=355,
        placeholder=(
            "Paste the job requirements, "
            "responsibilities and qualifications..."
        )
    )

analyze_button = st.button(
    "🚀 Analyze Resume Match",
    use_container_width=True,
    type="primary"
)

if analyze_button:

    try:
        resume_text = (
            extract_text(uploaded_file)
            if uploaded_file
            else resume_input
        )

        if not resume_text.strip():
            st.warning("Please provide your resume.")
            st.stop()

        if not job_description.strip():
            st.warning(
                "Please provide the job description."
            )
            st.stop()

        with st.spinner("Analyzing your resume..."):
            result = analyze_resume(
                resume_text,
                job_description
            )

        st.session_state["result"] = result

    except Exception as error:
        st.error(f"Unable to analyze: {error}")
        st.stop()

if "result" in st.session_state:

    result = st.session_state["result"]
    score = result["score"]

    if score >= 80:
        color = "#22C55E"
        rating = "Excellent Text Match"
    elif score >= 60:
        color = "#84CC16"
        rating = "Good Text Match"
    elif score >= 40:
        color = "#F59E0B"
        rating = "Moderate Text Match"
    else:
        color = "#EF4444"
        rating = "Low Text Match"

    st.divider()
    st.header("📊 Match Analysis Dashboard")

    st.markdown(f"""
    <div class="score-card">
        <p>OVERALL MATCH SCORE</p>
        <div class="score-number"
             style="color:{color}">
            {score:.1f}%
        </div>
        <h3 style="color:{color}">
            {rating}
        </h3>
    </div>
    """, unsafe_allow_html=True)

    st.progress(score / 100)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Keyword Coverage",
        f'{result["keyword_score"]:.1f}%'
    )

    c2.metric(
        "Text Similarity",
        f'{result["similarity_score"]:.1f}%'
    )

    c3.metric(
        "Matching Keywords",
        len(result["matched"])
    )

    c4.metric(
        "Missing Keywords",
        len(result["missing"])
    )

    st.divider()

    tab1, tab2, tab3 = st.tabs([
        "✅ Matching Keywords",
        "❌ Missing Keywords",
        "💡 Recommendations"
    ])

    with tab1:
        if result["matched"]:
            tags = "".join(
                f'<span class="keyword matched">'
                f'{escape(word)}</span>'
                for word in result["matched"]
            )

            st.markdown(
                tags,
                unsafe_allow_html=True
            )
        else:
            st.info("No matching keywords found.")

    with tab2:
        if result["missing"]:
            tags = "".join(
                f'<span class="keyword missing">'
                f'{escape(word)}</span>'
                for word in result["missing"]
            )

            st.markdown(
                tags,
                unsafe_allow_html=True
            )
        else:
            st.success(
                "All extracted keywords are covered."
            )

    with tab3:
        for recommendation in result["recommendations"]:
            st.info(recommendation)

    report = f"""
RESUMEMATCH ANALYSIS REPORT

Overall Match: {score:.1f}%
Keyword Coverage: {result['keyword_score']:.1f}%
Text Similarity: {result['similarity_score']:.1f}%

MATCHING KEYWORDS
{', '.join(result['matched'])}

MISSING KEYWORDS
{', '.join(result['missing'])}

RECOMMENDATIONS
{chr(10).join(result['recommendations'])}

This score is a text-matching estimate,
not an official ATS or hiring decision.
"""

    st.download_button(
        "📥 Download Analysis Report",
        data=report,
        file_name="resume_match_report.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.caption(
        "Disclaimer: This score is a text-matching "
        "estimate, not an official ATS score or "
        "prediction of hiring success."
    )

st.divider()

st.markdown(
    "<center>ResumeMatch · Open Source · MIT License</center>",
    unsafe_allow_html=True
)
