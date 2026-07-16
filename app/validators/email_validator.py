import re


class EmailValidator:

    EMAIL_PATTERN = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    def validate(self, email):

        if email is None:
            return False, "Email is required."

        email = email.strip()

        if email == "":
            return False, "Email is required."

        if not re.match(self.EMAIL_PATTERN, email):
            return False, "Invalid email format."

        return True, ""