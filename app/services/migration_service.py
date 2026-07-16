import csv
import os
from datetime import datetime

from app.models.client import Client
from app.models.migration_job import MigrationJob

from app.validators.validation_engine import ValidationEngine

from app.repositories.client_repository import ClientRepository
from app.repositories.migration_repository import MigrationRepository

from app.utils.logger import MigrationLogger
from app.utils.audit_logger import AuditLogger
from app.utils.quarantine import Quarantine
from app.utils.backup_manager import BackupManager


class MigrationService:

    def __init__(self):

        self.validation_engine = ValidationEngine()

        self.client_repository = ClientRepository()

        self.migration_repository = MigrationRepository()

        self.logger = MigrationLogger()

        self.audit_logger = AuditLogger()

        self.quarantine = Quarantine()

        self.backup_manager = BackupManager()

    def read_csv(self, filepath):

        started_at = datetime.now()

        filename = os.path.basename(filepath)

        self.audit_logger.log(
            "SYSTEM",
            "MIGRATION_STARTED",
            filename
        )

        backup_file = self.backup_manager.create_backup()

        clients = []

        successful_records = 0

        failed_records = 0

        status = "Completed"

        try:

            with open(
                filepath,
                newline="",
                encoding="utf-8"
            ) as csvfile:

                reader = csv.DictReader(csvfile)

# Clean up header names
                reader.fieldnames = [
                    header.strip().replace('"', "").replace("\ufeff", "")
                    for header in reader.fieldnames
                ]
                print("Field Names:", reader.fieldnames)

                for row in reader:

                    client = Client(

                        name=row["name"],

                        email=row["email"],

                        phone=row["phone"]

                    )
                    print(row)


                    errors = self.validation_engine.validate(client)

                    if errors:

                        self.logger.log_error(
                            client,
                            errors
                        )

                        self.quarantine.save(client)

                        failed_records += 1

                    else:

                        self.client_repository.save_client(
                            client
                        )

                        successful_records += 1

                    clients.append(client)

        except Exception as exception:

            status = "Failed"

            self.backup_manager.restore_backup(
                backup_file
            )

            self.logger.log_exception(
                exception
            )

            self.audit_logger.log(
                "SYSTEM",
                "MIGRATION_FAILED",
                str(exception)
            )

        finally:

            finished_at = datetime.now()

            job = MigrationJob(

                filename=filename,

                started_at=started_at.isoformat(),

                finished_at=finished_at.isoformat(),

                total_records=len(clients),

                successful_records=successful_records,

                failed_records=failed_records,

                status=status

            )

            self.migration_repository.save_job(job)

            if status == "Completed":

                self.audit_logger.log(

                    "SYSTEM",

                    "MIGRATION_COMPLETED",

                    f"{successful_records} success, {failed_records} failed"

                )

        return clients