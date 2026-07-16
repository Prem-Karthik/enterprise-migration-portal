from app.database.database_manager import DatabaseManager


class MigrationRepository:

    def __init__(self):
        self.database = DatabaseManager()

    def save_job(self, job):

        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO migration_jobs(

                filename,
                started_at,
                finished_at,
                total_records,
                successful_records,
                failed_records,
                status

            )

            VALUES(?,?,?,?,?,?,?)

            """,
            (
                job.filename,
                job.started_at,
                job.finished_at,
                job.total_records,
                job.successful_records,
                job.failed_records,
                job.status
            )
        )

        connection.commit()
        connection.close()

    def get_all_jobs(self):

        connection = self.database.connect()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT

                id,
                filename,
                started_at,
                status,
                successful_records,
                failed_records

            FROM migration_jobs

            ORDER BY id DESC
            """
        )

        rows = cursor.fetchall()

        connection.close()

        return rows