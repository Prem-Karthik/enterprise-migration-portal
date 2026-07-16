from app.database.database_manager import DatabaseManager
from app.models.user import User


class UserRepository:

    def __init__(self):
        self.database = DatabaseManager()

    def find_by_username(self, username):

        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT
                id,
                username,
                password_hash
            FROM users
            WHERE username = ?
            """,
            (username,)
        )

        row = cursor.fetchone()

        connection.close()

        if row is None:
            return None

        return User(
            user_id=row["id"],
            username=row["username"],
            password_hash=row["password_hash"]
        )