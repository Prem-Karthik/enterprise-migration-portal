import csv
import os


class Quarantine:

    def __init__(self):

        os.makedirs("reports", exist_ok=True)

        self.file_path = "reports/invalid_clients.csv"

    def save(self, client):

        file_exists = os.path.exists(self.file_path)

        with open(
            self.file_path,
            "a",
            newline="",
            encoding="utf-8"
        ) as csvfile:

            writer = csv.writer(csvfile)

            if not file_exists:

                writer.writerow([
                    "Name",
                    "Email",
                    "Phone"
                ])

            writer.writerow([
                client.name,
                client.email,
                client.phone
            ])