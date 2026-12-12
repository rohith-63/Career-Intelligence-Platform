from flask import Blueprint, render_template, request
from ..services.resume_ai import analyze_resume

resume_bp = Blueprint("resume", __name__, url_prefix="/resume")


@resume_bp.route("/", methods=["GET", "POST"])
def resume():
    result = None
    if request.method == "POST":
        result = analyze_resume(request.form["resume_text"], request.form["job_description"])
    return render_template("resume.html", result=result,
                           resume_text=request.form.get("resume_text", ""),
                           job_description=request.form.get("job_description", ""))
