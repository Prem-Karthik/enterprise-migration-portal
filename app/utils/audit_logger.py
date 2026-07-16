from datetime import datetime
import os


class AuditLogger:

    def __init__(self):

        os.makedirs("logs", exist_ok=True)

        self.log_file = "logs/audit_log.txt"

    def log(self, username, action, details=""):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(self.log_file, "a", encoding="utf-8") as file:

            file.write(
                f"[{timestamp}] | "
                f"{username} | "
                f"{action} | "
                f"{details}\n"
            )