from flask import Flask, render_template, request, redirect, url_for
from database import *

app = Flask(__name__)

create_table()


@app.route("/")
def index():
    students = get_all_students()
    return render_template(
        "index.html",
        students=students,
        message="",
        student=None
    )


@app.route("/search", methods=["POST"])
def search():
    student_id = request.form["id"]

    student = search_student(student_id)
    students = get_all_students()

    if student:
        return render_template(
            "index.html",
            students=students,
            student=student,
            message="ITEM IS FOUND"
        )
    else:
        return render_template(
            "index.html",
            students=students,
            student=None,
            message="ITEM IS NOT FOUND"
        )


@app.route("/add", methods=["POST"])
def add():

    data = (
        request.form["id"],
        request.form["lastname"],
        request.form["firstname"],
        request.form["course"],
        request.form["level"]
    )

    add_student(data)

    return redirect(url_for("index"))


@app.route("/edit", methods=["POST"])
def edit():

    data = (
        request.form["lastname"],
        request.form["firstname"],
        request.form["course"],
        request.form["level"],
        request.form["id"]
    )

    update_student(data)

    return redirect(url_for("index"))


@app.route("/delete", methods=["POST"])
def delete():

    delete_student(request.form["id"])

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)