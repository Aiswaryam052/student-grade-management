from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = {}

# Grade Function (same as console version)
def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "Fail"


# Home Page (View Students)
@app.route("/")
def home():
    return render_template("index.html", students=students)


# Add Student
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        m1 = int(request.form["m1"])
        m2 = int(request.form["m2"])
        m3 = int(request.form["m3"])

        avg = (m1 + m2 + m3) / 3
        grade = calculate_grade(avg)

        students[name] = {
            "marks": [m1, m2, m3],
            "average": avg,
            "grade": grade
        }

        return redirect("/")

    return render_template("add.html")


# Search Student
@app.route("/search", methods=["GET", "POST"])
def search():
    result = None
    if request.method == "POST":
        name = request.form["name"]
        result = students.get(name)

    return render_template("search.html", result=result)


# Delete Student
@app.route("/delete/<name>")
def delete(name):
    if name in students:
        del students[name]
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)