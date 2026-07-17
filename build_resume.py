"""Generates Resume.pdf — a clean, ATS-friendly one-page resume matching the portfolio."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.enums import TA_LEFT

NAVY = HexColor("#111827")
ACCENT = HexColor("#4f46e5")
GREY = HexColor("#4b5563")
LIGHT = HexColor("#9ca3af")

styles = {
    "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=18, textColor=NAVY, spaceAfter=1),
    "role": ParagraphStyle("role", fontName="Helvetica-Bold", fontSize=10, textColor=ACCENT, spaceAfter=3),
    "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=8.3, textColor=GREY, spaceAfter=6),
    "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=10, textColor=NAVY,
                               spaceBefore=7, spaceAfter=3, letterSpacing=0.5),
    "job": ParagraphStyle("job", fontName="Helvetica-Bold", fontSize=9.3, textColor=NAVY, spaceAfter=0),
    "period": ParagraphStyle("period", fontName="Helvetica-Oblique", fontSize=8, textColor=ACCENT, spaceAfter=1.5),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=8.7, textColor=GREY, leading=11.3, spaceAfter=4.5,
                            alignment=TA_LEFT),
    "skill": ParagraphStyle("skill", fontName="Helvetica", fontSize=8.7, textColor=GREY, leading=11.3, spaceAfter=2.5),
}

doc = SimpleDocTemplate(
    "Resume.pdf", pagesize=A4,
    leftMargin=18 * mm, rightMargin=18 * mm, topMargin=13 * mm, bottomMargin=13 * mm,
)

story = []


def section(title):
    story.append(Paragraph(title.upper(), styles["section"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=HexColor("#e5e7eb"), spaceAfter=3))


# Header
story.append(Paragraph("Yashas C Gowda", styles["name"]))
story.append(Paragraph("Data Analytics &amp; AI Engineer", styles["role"]))
story.append(Paragraph(
    "yashasg434@gmail.com &nbsp;|&nbsp; +91 8951553366 &nbsp;|&nbsp; "
    "linkedin.com/in/yashas-gowda-50a7a7313 &nbsp;|&nbsp; github.com/YashasCGowda",
    styles["contact"]
))

# Summary
section("Summary")
story.append(Paragraph(
    "Final-year Computer Science student focused on data analytics and applied AI. "
    "Experienced across the full pipeline — ingestion, cleaning, exploratory analysis, "
    "modeling and dashboarding — with hands-on work building AI-assisted analytics tools, "
    "a churn-prediction platform and BI dashboards, plus internships spanning Android + "
    "Generative AI and full-stack fintech.",
    styles["body"]
))

# Skills
section("Skills")
skills = [
    ("Programming", "Python"),
    ("Data &amp; ML", "NumPy, Pandas, Scikit-learn, Statistics"),
    ("Visualization", "Matplotlib, Seaborn, Power BI"),
    ("Databases", "SQL"),
]
for label, val in skills:
    story.append(Paragraph(f"<b>{label}:</b> {val}", styles["skill"]))

# Projects
section("Projects")
projects = [
    ("AI-Based Data Analytics Assistant",
     "Automated data ingestion, cleaning, EDA and insight generation, wrapped in a Flask "
     "interface for real-time upload, dashboards and exportable reports."),
    ("Customer Churn Analytics Platform",
     "Identified at-risk customers and predicted churn probability, with visual segment "
     "analysis using Matplotlib and Seaborn to support retention decisions."),
    ("AI-Powered Business Intelligence Platform",
     "Automated data analysis, reporting and trend detection with interactive dashboards "
     "presenting KPIs and business metrics clearly."),
    ("AI-Powered Resume Screening &amp; Ranking System",
     "Built an ML/NLP system to extract skills and rank candidates by job fit, served "
     "through a Flask REST backend with a clean review UI."),
]
for title, desc in projects:
    story.append(Paragraph(title, styles["job"]))
    story.append(Paragraph(desc, styles["body"]))

# Experience
section("Experience")
experience = [
    ("Android App Development Using Gen AI — Mane Kelsa", "Feb 2026 – May 2026",
     "Built the 'Mane Kelsa' Android app using Kotlin and Generative AI for smart job "
     "recommendations and real-time assistance; integrated Firebase, Room Database and "
     "REST APIs for authentication, job listings and AI-based features."),
    ("Digital Payment Wallet (Paytm Clone)", "Dec 2024 – Jan 2025",
     "Developed a digital wallet using Python, Django REST Framework and MySQL with secure "
     "authentication, OTP/email verification, and add/send money, balance and "
     "transaction-history modules on optimized, scalable queries."),
]
for role, period, desc in experience:
    story.append(Paragraph(role, styles["job"]))
    story.append(Paragraph(period, styles["period"]))
    story.append(Paragraph(desc, styles["body"]))

# Achievements
section("Achievements")
story.append(Paragraph(
    "<b>2nd Place — Hackathon:</b> AI-powered system to analyze, track and predict carbon "
    "emissions using real-time data and machine-learning models.", styles["body"]
))
story.append(Paragraph(
    "<b>2nd Place — Project Exhibition:</b> Recognized for strong mathematical foundations "
    "built through daily Python-based calculations, visualizations and problem-solving.",
    styles["body"]
))

# Education
section("Education")
education = [
    ("B.E — Computer Science &amp; Engineering", "City Engineering College, VTU, Bangalore", "2022 – 2026"),
    ("Pre-University — PCMB", "PES PU College, Bangalore", "2020 – 2022"),
    ("Secondary School Leaving Certificate", "Holy Child English High School, Bangalore", "2020"),
]
for degree, school, period in education:
    story.append(Paragraph(degree, styles["job"]))
    story.append(Paragraph(f"{school} &nbsp;·&nbsp; {period}", styles["period"]))

doc.build(story)
print("Resume.pdf built.")
