from flask import Flask, render_template, request
import numpy as np

app = Flask(__name__)

students = []

# Fixed subjects
subjects = [
    "English",
    "Urdu",
    "Mathematics",
    "Physics",
    "Computer Science",
    "Islamiat"
]


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        name = request.form["name"]
        father_name = request.form["father_name"]
        roll_no = request.form["roll_no"]
        student_class = request.form["student_class"]
        institution_type = request.form["institution_type"]
        institution_names = [
            name.strip()
            for name in request.form.getlist("institution_name[]")
            if name.strip()
        ]
        if not institution_names:
            return "Enter at least one institution name.", 400
        institution_name = ", ".join(institution_names)

        student_subjects = [
            name.strip()
            for name in request.form.getlist("subject_name[]")
            if name.strip()
        ]
        marks = np.array([
            int(mark)
            for mark in request.form.getlist("subject_mark[]")
        ])
        max_marks = np.array([
            int(max_mark)
            for max_mark in request.form.getlist("subject_max_mark[]")
        ])
        total_marks = int(request.form.get("total_marks", "0"))

        if (
            len(student_subjects) != len(marks)
            or len(marks) != len(max_marks)
            or not marks.size
            or total_marks <= 0
            or np.any(max_marks <= 0)
            or np.any(marks < 0)
            or np.any(marks > max_marks)
        ):
            return "Enter valid subject names and marks.", 400

        obtained_marks = int(np.sum(marks))
        percentage = (obtained_marks / total_marks) * 100
        result = "PASS" if np.all(marks >= max_marks * 0.40) else "FAIL"

        student = {
            "name": name,
            "father_name": father_name,
            "roll_no": roll_no,
            "class": student_class,
            "institution_type": institution_type,
            "institution_name": institution_name,
            "marks": marks.tolist(),
            "max_marks": max_marks.tolist(),
            "subjects": student_subjects,
            "total_marks": total_marks,
            "obtained_marks": obtained_marks,
            "percentage": round(percentage, 2),
            "result": result
        }

        students.append(student)

    return render_template(
        "index.html",
        students=students,
        subjects=subjects
    )


if __name__ == "__main__":
    app.run(debug=True)