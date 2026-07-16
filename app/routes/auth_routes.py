from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from app.services.authentication_service import AuthenticationService
from app.utils.audit_logger import AuditLogger

auth_bp = Blueprint("auth", __name__)

authentication_service = AuthenticationService()
audit_logger = AuditLogger()


@auth_bp.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if authentication_service.authenticate(username, password):

            session["username"] = username

            audit_logger.log(
                username,
                "LOGIN",
                "Login successful"
            )

            return redirect(url_for("dashboard.dashboard"))

        flash("Invalid username or password.")

    return render_template("login.html")


@auth_bp.route("/logout")
def logout():

    username = session.get("username", "Unknown")

    audit_logger.log(
        username,
        "LOGOUT",
        "User logged out"
    )

    session.clear()

    return redirect(url_for("auth.login"))