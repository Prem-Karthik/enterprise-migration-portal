import sqlite3
from werkzeug.security import generate_password_hash


class DatabaseManager:

    def __init__(self, database_name="enterprise.db"):
        self.database_name = database_name

    def connect(self):
        """
        Creates and returns a SQLite connection.
        """
        connection = sqlite3.connect(self.database_name)

        # Allows accessing columns by name
        connection.row_factory = sqlite3.Row

        return connection

    def initialize_database(self):
        """
        Creates all required database tables and inserts
        the default administrator account.
        """

        connection = self.connect()
        cursor = connection.cursor()

        # --------------------------------------------------
        # Users Table
        # --------------------------------------------------

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT UNIQUE NOT NULL,

            password_hash TEXT NOT NULL

        )
        """)

        # --------------------------------------------------
        # Clients Table
        # --------------------------------------------------

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS clients(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            email TEXT UNIQUE NOT NULL,

            phone TEXT NOT NULL

        )
        """)

        # --------------------------------------------------
        # Migration Jobs Table
        # --------------------------------------------------

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS migration_jobs(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            filename TEXT NOT NULL,

            started_at TEXT NOT NULL,

            finished_at TEXT NOT NULL,

            total_records INTEGER NOT NULL,

            successful_records INTEGER NOT NULL,

            failed_records INTEGER NOT NULL,

            status TEXT NOT NULL

        )
        """)

        # --------------------------------------------------
        # Default Admin User
        # --------------------------------------------------

        cursor.execute(
            """
            SELECT id
            FROM users
            WHERE username = ?
            """,
            ("admin",)
        )

        admin = cursor.fetchone()

        if admin is None:

            password_hash = generate_password_hash("admin123")

            cursor.execute(
                """
                INSERT INTO users(
                    username,
                    password_hash
                )
                VALUES(?,?)
                """,
                (
                    "admin",
                    password_hash
                )
            )

        connection.commit()
        connection.close()

        print("✅ Database initialized successfully.")