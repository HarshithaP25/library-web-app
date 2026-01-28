from flask import Blueprint, render_template, request, redirect, url_for
from database import get_db
from auth import role_required

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")


@admin_bp.route("/dashboard")
@role_required("admin")
def dashboard(decoded):
    return render_template("admin/dashboard.html", user=decoded["username"])


@admin_bp.route("/books")
@role_required("admin")
def view_books(decoded):
    db = get_db()
    books = db.execute("SELECT * FROM books").fetchall()
    db.close()
    return render_template("admin/books.html", books=books)


@admin_bp.route("/books/add", methods=["GET", "POST"])
@role_required("admin")
def add_book(decoded):
    if request.method == "POST":
        title = request.form["title"]
        author = request.form["author"]

        db = get_db()
        db.execute(
            "INSERT INTO books (title, author, available) VALUES (?, ?, 1)",
            (title, author),
        )
        db.commit()
        db.close()

        return redirect(url_for("admin.view_books"))

    return render_template("admin/add_book.html")
