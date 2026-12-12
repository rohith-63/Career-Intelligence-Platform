from flask import Blueprint, render_template, request
from ..services.admission_ai import evaluate_admission

admission_bp = Blueprint("admission", __name__, url_prefix="/admission")


@admission_bp.route("/", methods=["GET", "POST"])
def admission():
    results = None
    marks = {}
    if request.method == "POST":
        subjects = ["math", "physics", "chemistry", "biology", "english", "accounts"]
        marks = {s: float(request.form.get(s, 0) or 0) for s in subjects}
        results = evaluate_admission(marks)
    return render_template("admission.html", results=results, marks=marks)
