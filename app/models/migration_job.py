class MigrationJob:

    def __init__(
        self,
        filename,
        started_at,
        finished_at,
        total_records,
        successful_records,
        failed_records,
        status
    ):
        self.filename = filename
        self.started_at = started_at
        self.finished_at = finished_at
        self.total_records = total_records
        self.successful_records = successful_records
        self.failed_records = failed_records
        self.status = status

    def __repr__(self):
        return (
            f"MigrationJob("
            f"filename='{self.filename}', "
            f"status='{self.status}')"
        )