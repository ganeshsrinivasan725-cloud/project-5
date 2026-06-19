from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

# Secret key for session
app.secret_key = "mysecretkey"

# Database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)


# Employee Table
class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))


with app.app_context():
    db.create_all()


# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin":

            session["user"] = username
            return redirect("/")

        return "Invalid Credentials"

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/login")


# ---------------- HOME ----------------
@app.route("/")
def home():

    if "user" not in session:
        return redirect("/login")

    return render_template("index.html")


# ---------------- ADD ----------------
@app.route("/add", methods=["GET", "POST"])
def add():

    if "user" not in session:
        return redirect("/login")

    if request.method == "POST":

        emp = Employee(
            name=request.form["name"],
            email=request.form["email"]
        )

        db.session.add(emp)
        db.session.commit()

        return redirect("/employees")

    return render_template("add.html")


# ---------------- VIEW ----------------
@app.route("/employees")
def employees():

    if "user" not in session:
        return redirect("/login")

    data = Employee.query.all()

    return render_template("employees.html", employees=data)


# ---------------- UPDATE ----------------
@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):

    if "user" not in session:
        return redirect("/login")

    emp = Employee.query.get(id)

    if request.method == "POST":

        emp.name = request.form["name"]
        emp.email = request.form["email"]

        db.session.commit()

        return redirect("/employees")

    return render_template("update.html", employee=emp)


# ---------------- DELETE ----------------
@app.route("/delete/<int:id>")
def delete(id):

    if "user" not in session:
        return redirect("/login")

    emp = Employee.query.get(id)

    db.session.delete(emp)
    db.session.commit()

    return redirect("/employees")


if __name__ == "__main__":
    app.run(debug=True)