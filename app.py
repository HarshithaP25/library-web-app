from flask import Flask, render_template, request, redirect, url_for, make_response
import bcrypt
from database import init_db, get_db
from auth import create_jwt
from admin import admin_bp
from member import member_bp

app = Flask(__name__)

app.register_blueprint(admin_bp)
app.register_blueprint(member_bp)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = bcrypt.hashpw(request.form["password"].encode(), bcrypt.gensalt())
        role = request.form["role"]

        db = get_db()
        db.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            (username, password, role),
        )
        db.commit()
        db.close()

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"].encode()

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE username=?", (username,)
        ).fetchone()
        db.close()

        if user and bcrypt.checkpw(password, user[2]):
            token = create_jwt(user[1], user[3])
            resp = make_response(
                redirect(
                    "/admin/dashboard" if user[3] == "admin" else "/member/dashboard"
                )
            )
            resp.set_cookie("access_token", token, httponly=True)
            return resp

    return render_template("login.html")


@app.route("/logout")
def logout():
    resp = make_response(redirect(url_for("login")))
    resp.delete_cookie("access_token")
    return resp


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
