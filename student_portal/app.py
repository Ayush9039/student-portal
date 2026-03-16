from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Demo student data
student = {
    "roll": "101",
    "password": "1234",
    "name": "Ayush Mishra",
    "attendance": "82%",
    "subjects": {
        "Math": 78,
        "AI": 85,
        "OS": 74
    }
}

@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        roll = request.form["roll"]
        password = request.form["password"]

        if roll == student["roll"] and password == student["password"]:
            return redirect(url_for("dashboard"))
        else:
            return "Invalid Login"

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html", student=student)


if __name__ == "__main__":
    app.run(debug=True)