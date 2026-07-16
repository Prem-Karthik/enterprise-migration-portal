import os

from flask import (
    Blueprint,
    render_template,
    request,
    session,
    redirect,
    url_for
)

from app.services.migration_service import MigrationService
from app.repositories.migration_repository import MigrationRepository
from app.utils.audit_logger import AuditLogger

migration_bp = Blueprint("migration", __name__)

migration_service = MigrationService()
migration_repository = MigrationRepository()
audit_logger = AuditLogger()


@migration_bp.route("/upload", methods=["GET", "POST"])
def upload():

    if "username" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":

        file = request.files["csv_file"]

        upload_folder = "data/uploads"

        os.makedirs(upload_folder, exist_ok=True)

        filepath = os.path.join(
            upload_folder,
            file.filename
        )

        file.save(filepath)

        audit_logger.log(
            session["username"],
            "FILE_UPLOAD",
            file.filename
        )

        clients = migration_service.read_csv(filepath)

        return render_template(
            "upload.html",
            message=f"Migration completed. {len(clients)} records processed."
        )

    return render_template("upload.html")


@migration_bp.route("/history")
def history():

    if "username" not in session:
        return redirect(url_for("auth.login"))

    jobs = migration_repository.get_all_jobs()

    return render_template(
        "history.html",
        jobs=jobs
    )