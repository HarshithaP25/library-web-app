from flask import Blueprint, render_template
from database import get_db
from auth import role_required

member_bp = Blueprint("member", __name__, url_prefix="/member")


@member_bp.route("/dashboard")
@role_required("member")
def dashboard(decoded):
    return render_template("member/dashboard.html", user=decoded["username"])


@member_bp.route("/books")
@role_required("member")
def view_books(decoded):
    db = get_db()
    books = db.execute("SELECT * FROM books WHERE available = 1").fetchall()
    db.close()
    return render_template("member/books.html", books=books)
