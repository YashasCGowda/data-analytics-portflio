"""
Yashas C Gowda — Professional Portfolio
Run with:  streamlit run portfolio.py
"""

import io
import base64

import streamlit as st

try:
    import qrcode
    QR_AVAILABLE = True
except ImportError:
    QR_AVAILABLE = False


# ----------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------
st.set_page_config(
    page_title="Yashas C Gowda | Data Analytics Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------
# DATA
# ----------------------------------------------------------------------
NAME = "Yashas C Gowda"
TITLE = "Data Analytics & AI Engineer"
TAGLINE = "Turning raw data into decisions — Python, ML and BI, end to end."
EMAIL = "yashasg434@gmail.com"
PHONE = "+91 8951553366"
LINKEDIN = "https://www.linkedin.com/in/yashas-gowda-50a7a7313"
GITHUB = "https://github.com/YashasCGowda"

SKILLS = {
    "Programming": ["Python"],
    "Data & ML": ["NumPy", "Pandas", "Scikit-learn", "Statistics"],
    "Visualization": ["Matplotlib", "Seaborn", "Power BI"],
    "Databases": ["SQL"],
}

PROJECTS = [
    {
        "title": "AI-Based Data Analytics Assistant",
        "desc": "Automated data ingestion, cleaning, EDA and insight generation, wrapped "
                "in a Flask interface for real-time upload, dashboards and exportable reports.",
        "stack": ["Python", "Flask", "Pandas", "Scikit-learn"],
    },
    {
        "title": "Customer Churn Analytics Platform",
        "desc": "Identifies at-risk customers and predicts churn probability, with visual "
                "segment analysis to guide retention strategy.",
        "stack": ["Python", "Pandas", "Scikit-learn", "Seaborn"],
    },
    {
        "title": "AI-Powered Business Intelligence Platform",
        "desc": "Automates analysis, reporting and trend detection, with interactive "
                "dashboards surfacing KPIs in a clear, actionable format.",
        "stack": ["Python", "Matplotlib", "Seaborn"],
    },
    {
        "title": "AI-Powered Resume Screening & Ranking System",
        "desc": "ML + NLP system that extracts skills and ranks candidates by job fit, "
                "served through a Flask REST backend with a clean review UI.",
        "stack": ["Python", "Scikit-learn", "NLP", "Flask"],
    },
]

EXPERIENCE = [
    {
        "role": "Android App Development Using Gen AI — Mane Kelsa",
        "period": "Feb 2026 – May 2026",
        "desc": "Built the 'Mane Kelsa' Android app using Kotlin and Generative AI for smart "
                "job recommendations and real-time assistance; integrated Firebase, Room "
                "Database and REST APIs for auth, job listings and AI-based features.",
    },
    {
        "role": "Digital Payment Wallet (Paytm Clone)",
        "period": "Dec 2024 – Jan 2025",
        "desc": "Developed a digital wallet using Python, Django REST Framework and MySQL "
                "with secure auth, OTP/email verification, and add/send money, balance and "
                "transaction-history modules on optimized, scalable queries.",
    },
]

ACHIEVEMENTS = [
    ("2nd Place — Hackathon",
     "AI-powered system to analyze, track and predict carbon emissions using real-time "
     "data and machine-learning models."),
    ("2nd Place — Project Exhibition",
     "Recognized for strong mathematical foundations built through daily Python-based "
     "calculations, visualizations and problem-solving."),
]

EDUCATION = [
    ("B.E — Computer Science & Engineering", "City Engineering College, VTU, Bangalore", "2022 – 2026"),
    ("Pre-University — PCMB", "PES PU College, Bangalore", "2020 – 2022"),
    ("Secondary School Leaving Certificate", "Holy Child English High School, Bangalore", "2020"),
]


# ----------------------------------------------------------------------
# QR CODE
# ----------------------------------------------------------------------
def make_qr(data: str) -> str:
    if not QR_AVAILABLE or not data:
        return ""
    qr = qrcode.QRCode(
        version=2,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=2,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0f1420", back_color="#ffffff").convert("RGB")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode()


# ----------------------------------------------------------------------
# CSS — clean, minimal, professional
# ----------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
#MainMenu, footer, header {visibility: hidden;}
.block-container { padding-top: 2rem; padding-bottom: 3rem; max-width: 900px; }

.stApp { background: #0f1420; color: #e5e7eb; }

/* Hero */
.hero { padding: 1.5rem 0 2rem; border-bottom: 1px solid #232a3b; margin-bottom: 2rem; }
.hero h1 { font-size: 2.2rem; font-weight: 800; margin: 0 0 0.15rem; color: #f9fafb; letter-spacing: -0.02em; }
.hero .role { font-size: 1.05rem; color: #818cf8; font-weight: 600; margin-bottom: 0.5rem; }
.hero .tagline { color: #9ca3af; font-size: 0.98rem; margin-bottom: 1rem; }
.link-row { display: flex; gap: 1.1rem; flex-wrap: wrap; font-size: 0.9rem; }
.link-row a { color: #cbd5e1; text-decoration: none; border-bottom: 1px solid transparent; }
.link-row a:hover { color: #818cf8; border-bottom: 1px solid #818cf8; }

/* Section titles */
.section-title {
    font-size: 1.15rem; font-weight: 700; color: #f9fafb;
    margin: 2.2rem 0 1rem; text-transform: uppercase; letter-spacing: 0.04em;
    display: flex; align-items: center; gap: 0.6rem;
}
.section-title::after { content: ""; flex: 1; height: 1px; background: #232a3b; }

/* Card */
.card { background: #161c2c; border: 1px solid #232a3b; border-radius: 10px; padding: 1.1rem 1.3rem; margin-bottom: 0.9rem; }
.card h4 { margin: 0 0 0.3rem; font-size: 1.02rem; font-weight: 700; color: #f3f4f6; }
.card p { margin: 0; font-size: 0.92rem; color: #9ca3af; line-height: 1.55; }
.card .period { font-size: 0.82rem; color: #818cf8; font-weight: 600; margin-bottom: 0.35rem; }

/* Skill tags */
.skill-group { margin-bottom: 0.9rem; }
.skill-label { font-size: 0.85rem; font-weight: 700; color: #cbd5e1; margin-bottom: 0.4rem; }
.tag-row { display: flex; flex-wrap: wrap; gap: 0.4rem; }
.tag { background: #1e2438; color: #a5b4fc; border: 1px solid #2f3752; padding: 0.28rem 0.75rem;
       border-radius: 6px; font-size: 0.82rem; font-weight: 500; }

/* Project stack chips */
.stack-row { display: flex; flex-wrap: wrap; gap: 0.35rem; margin-top: 0.55rem; }
.chip { background: #1c2233; color: #9ca3af; padding: 0.18rem 0.6rem; border-radius: 999px; font-size: 0.75rem; }

/* Contact */
.contact-box { display: flex; gap: 2.5rem; align-items: center; flex-wrap: wrap; background: #161c2c;
               border: 1px solid #232a3b; border-radius: 12px; padding: 1.6rem; }
.qr-img { width: 150px; height: 150px; border-radius: 8px; border: 1px solid #232a3b; }
.contact-details p { margin: 0.15rem 0; font-size: 0.92rem; color: #cbd5e1; }
.contact-details a { color: #818cf8; }
.footer-note { text-align: center; color: #6b7280; font-size: 0.8rem; margin-top: 2.5rem; }
</style>
""", unsafe_allow_html=True)


# ----------------------------------------------------------------------
# HERO
# ----------------------------------------------------------------------
st.markdown(f"""
<div class="hero">
    <h1>{NAME}</h1>
    <div class="role">{TITLE}</div>
    <div class="tagline">{TAGLINE}</div>
    <div class="link-row">
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="tel:{PHONE.replace(' ', '')}">{PHONE}</a>
        <a href="{LINKEDIN}" target="_blank">LinkedIn</a>
        <a href="{GITHUB}" target="_blank">GitHub</a>
    </div>
</div>
""", unsafe_allow_html=True)


# ----------------------------------------------------------------------
# ABOUT
# ----------------------------------------------------------------------
st.markdown('<div class="section-title">About</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="card">
<p>Final-year Computer Science student focused on data analytics and applied AI. Comfortable
across the full pipeline — ingestion, cleaning, exploratory analysis, modeling and dashboarding
— with hands-on work building AI-assisted analytics tools, a churn-prediction platform and BI
dashboards, alongside internships spanning Android + Generative AI and full-stack fintech.</p>
</div>
""", unsafe_allow_html=True)


# ----------------------------------------------------------------------
# SKILLS
# ----------------------------------------------------------------------
st.markdown('<div class="section-title">Skills</div>', unsafe_allow_html=True)
skill_html = '<div class="card">'
for cat, items in SKILLS.items():
    tags = "".join([f'<span class="tag">{s}</span>' for s in items])
    skill_html += f'<div class="skill-group"><div class="skill-label">{cat}</div><div class="tag-row">{tags}</div></div>'
skill_html += "</div>"
st.markdown(skill_html, unsafe_allow_html=True)


# ----------------------------------------------------------------------
# PROJECTS
# ----------------------------------------------------------------------
st.markdown('<div class="section-title">Projects</div>', unsafe_allow_html=True)
pcols = st.columns(2)
for i, proj in enumerate(PROJECTS):
    chips = "".join([f'<span class="chip">{s}</span>' for s in proj["stack"]])
    with pcols[i % 2]:
        st.markdown(f"""
        <div class="card">
            <h4>{proj['title']}</h4>
            <p>{proj['desc']}</p>
            <div class="stack-row">{chips}</div>
        </div>
        """, unsafe_allow_html=True)


# ----------------------------------------------------------------------
# EXPERIENCE
# ----------------------------------------------------------------------
st.markdown('<div class="section-title">Experience</div>', unsafe_allow_html=True)
for exp in EXPERIENCE:
    st.markdown(f"""
    <div class="card">
        <h4>{exp['role']}</h4>
        <div class="period">{exp['period']}</div>
        <p>{exp['desc']}</p>
    </div>
    """, unsafe_allow_html=True)


# ----------------------------------------------------------------------
# ACHIEVEMENTS
# ----------------------------------------------------------------------
st.markdown('<div class="section-title">Achievements</div>', unsafe_allow_html=True)
for title, desc in ACHIEVEMENTS:
    st.markdown(f"""
    <div class="card"><h4>{title}</h4><p>{desc}</p></div>
    """, unsafe_allow_html=True)


# ----------------------------------------------------------------------
# EDUCATION
# ----------------------------------------------------------------------
st.markdown('<div class="section-title">Education</div>', unsafe_allow_html=True)
for degree, school, period in EDUCATION:
    st.markdown(f"""
    <div class="card">
        <h4>{degree}</h4>
        <div class="period">{school} · {period}</div>
    </div>
    """, unsafe_allow_html=True)


# ----------------------------------------------------------------------
# CONTACT + QR CODE
# ----------------------------------------------------------------------
st.markdown('<div class="section-title">Contact</div>', unsafe_allow_html=True)

st.caption(
    "Enter the link you want the QR code to open — your live portfolio URL once deployed "
    "(recommended), or a hosted copy of your resume PDF."
)
portfolio_url = st.text_input(
    "Link the QR code should open",
    value=LINKEDIN,
    help="Deploy this app (see README) and paste that URL here so the QR opens your full portfolio.",
)

qr_b64 = make_qr(portfolio_url)

col1, col2 = st.columns([1, 2])
with col1:
    if qr_b64:
        st.markdown(f'<img class="qr-img" src="data:image/png;base64,{qr_b64}" />', unsafe_allow_html=True)
    else:
        st.info("Install `qrcode[pil]` to render the QR code.")
with col2:
    st.markdown(f"""
    <div class="contact-details">
        <p><b>Email:</b> {EMAIL}</p>
        <p><b>Phone:</b> {PHONE}</p>
        <p><b>LinkedIn:</b> <a href="{LINKEDIN}" target="_blank">{LINKEDIN}</a></p>
        <p><b>GitHub:</b> <a href="{GITHUB}" target="_blank">{GITHUB}</a></p>
    </div>
    """, unsafe_allow_html=True)
    try:
        with open("Resume.pdf", "rb") as f:
            st.download_button(
                "Download Resume (PDF)", data=f.read(),
                file_name="Yashas_C_Gowda_Resume.pdf", mime="application/pdf",
            )
    except FileNotFoundError:
        pass

st.markdown(f'<div class="footer-note">© {NAME} · Built with Streamlit</div>', unsafe_allow_html=True)
