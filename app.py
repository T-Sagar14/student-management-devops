
from flask import Flask, render_template, request, redirect
import os

app = Flask(__name__)

# Store student records
students = []

# Home page
@app.route("/")
def home():
    return render_template("index.html", students=students)

# Add student
@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name")
    usn = request.form.get("usn")

    if name and usn:
        students.append({
            "name": name,
            "usn": usn
        })

    return redirect("/")

# Delete student
@app.route("/delete/<int:index>", methods=["POST"])
def delete_student(index):
    if 0 <= index < len(students):
        students.pop(index)

    return redirect("/")

# Run application
if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
