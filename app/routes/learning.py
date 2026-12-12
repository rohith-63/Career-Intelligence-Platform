from flask import Blueprint, render_template, request
from ..services.learning_ai import generate_learning_path

learning_bp = Blueprint("learning", __name__, url_prefix="/learning")


@learning_bp.route("/", methods=["GET", "POST"])
def learning():
    path = None
    if request.method == "POST":
        path = generate_learning_path(request.form["goal"], float(request.form["hours"]))
    return render_template("learning.html", path=path, goal=request.form.get("goal", ""))
