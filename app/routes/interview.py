from flask import Blueprint, render_template, request
from ..services.interview_ai import get_questions, evaluate_answer

interview_bp = Blueprint("interview", __name__, url_prefix="/interview")


@interview_bp.route("/", methods=["GET", "POST"])
def interview():
    questions, results = [], []
    if request.method == "POST":
        category = request.form.get("category") or None
        questions = get_questions(category)
        for i, q in enumerate(questions):
            answer = request.form.get(f"answer_{i}", "").strip()
            if answer:
                results.append({"question": q["question"], **evaluate_answer(q, answer)})
    return render_template("interview.html", questions=questions, results=results)
