from flask import Blueprint, render_template, request, flash, redirect, url_for
from ..models import list_students, add_student, get_student, delete_student
from ..config import Config

management_bp = Blueprint("management", __name__, url_prefix="/management")


@management_bp.route("/", methods=["GET"])
def index():
    return render_template("management.html", students=list_students(Config.DATABASE_PATH))


@management_bp.route("/add", methods=["POST"])
def add():
    ok = add_student(Config.DATABASE_PATH,
                     request.form["name"], request.form["email"],
                     request.form["course"], float(request.form["marks"]),
                     float(request.form["attendance"]))
    flash("Student added!" if ok else "Error: email already exists.", "success" if ok else "error")
    return redirect(url_for("management.index"))


@management_bp.route("/delete/<int:student_id>", methods=["POST"])
def delete(student_id):
    delete_student(Config.DATABASE_PATH, student_id)
    flash("Student removed.", "success")
    return redirect(url_for("management.index"))
