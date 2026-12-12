from flask import Blueprint, render_template, request
from ..services.performance_ai import predict_performance

performance_bp = Blueprint("performance", __name__, url_prefix="/performance")


@performance_bp.route("/", methods=["GET", "POST"])
def performance():
    result = None
    if request.method == "POST":
        result = predict_performance(
            study_hours=float(request.form["study_hours"]),
            attendance=float(request.form["attendance"]),
            past_score=float(request.form["past_score"]),
        )
    return render_template("performance.html", result=result)
