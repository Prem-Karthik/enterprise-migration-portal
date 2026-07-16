from app.database.database_manager import DatabaseManager


class ClientRepository:

    def __init__(self):
        self.database = DatabaseManager()

    def save_client(self, client):

        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO clients(
                name,
                email,
                phone
            )
            VALUES(?,?,?)

            ON CONFLICT(email)
            DO UPDATE SET

                name = excluded.name,
                phone = excluded.phone
            """,
            (
                client.name,
                client.email,
                client.phone
            )
        )

        connection.commit()
        connection.close()

    def get_all_clients(self):

        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                id,
                name,
                email,
                phone
            FROM clients
            ORDER BY name
        """)

        rows = cursor.fetchall()

        connection.close()

        return rows

    def search_clients(self, keyword):

        connection = self.database.connect()
        cursor = connection.cursor()

        keyword = f"%{keyword}%"

        cursor.execute(
            """
            SELECT
                id,
                name,
                email,
                phone
            FROM clients

            WHERE

                name LIKE ?
                OR email LIKE ?
                OR phone LIKE ?

            ORDER BY name
            """,
            (
                keyword,
                keyword,
                keyword
            )
        )

        rows = cursor.fetchall()

        connection.close()

        return rows