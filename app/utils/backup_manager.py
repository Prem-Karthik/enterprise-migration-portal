import os
import shutil
from datetime import datetime


class BackupManager:

    def __init__(self):

        self.database_file = "enterprise.db"

        self.backup_folder = "backup"

        os.makedirs(self.backup_folder, exist_ok=True)

    def create_backup(self):

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        backup_file = os.path.join(
            self.backup_folder,
            f"enterprise_{timestamp}.db"
        )

        shutil.copy2(
            self.database_file,
            backup_file
        )

        return backup_file

    def restore_backup(self, backup_file):

        shutil.copy2(
            backup_file,
            self.database_file
        )