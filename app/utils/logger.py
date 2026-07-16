from datetime import datetime
import os


class MigrationLogger:

    def __init__(self):
        self.log_file = "logs/error_log.txt"
        os.makedirs("logs", exist_ok=True)

    def log_error(self, client, errors):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.log_file, "a", encoding="utf-8") as file:

            file.write(
                f"[{timestamp}] "
                f"Client: {client.name} | "
                f"Email: {client.email} | "
                f"Errors: {', '.join(errors)}\n"
            )

    def log_exception(self, exception):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.log_file, "a", encoding="utf-8") as file:

            file.write(
                f"[{timestamp}] Exception: {str(exception)}\n"
            )