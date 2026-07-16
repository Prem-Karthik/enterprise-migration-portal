from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
)

from app.services.authentication_service import AuthenticationService
from app.database.database_manager import DatabaseManager

db = DatabaseManager()

db.initialize_database()


app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret"

@app.route("/")
def home():
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)