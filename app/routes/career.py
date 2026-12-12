from flask import Blueprint, render_template, request
from ..services.career_ai import recommend_careers

career_bp = Blueprint("career", __name__, url_prefix="/career")

SKILL_OPTIONS = ["python", "javascript", "sql", "git", "html", "css", "react",
                 "machine learning", "statistics", "excel", "communication",
                 "seo", "figma", "design", "linux", "networking", "security",
                 "deep learning", "analytics", "content writing", "prototyping",
                 "user research"]


@career_bp.route("/", methods=["GET", "POST"])
def career():
    results = None
    skills = []
    interests_raw = ""
    if request.method == "POST":
        skills = request.form.getlist("skills")
        interests_raw = request.form.get("interests", "")
        interests = [i.strip() for i in interests_raw.split(",") if i.strip()]
        results = recommend_careers(skills, interests)
    return render_template("career.html", results=results, skills=skills,
                           interests_raw=interests_raw, skill_options=SKILL_OPTIONS)
