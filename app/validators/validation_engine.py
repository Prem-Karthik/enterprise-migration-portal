from app.validators.name_validator import NameValidator
from app.validators.email_validator import EmailValidator
from app.validators.phone_validator import PhoneValidator


class ValidationEngine:

    def __init__(self):

        self.name_validator = NameValidator()
        self.email_validator = EmailValidator()
        self.phone_validator = PhoneValidator()

    def validate(self, client):

        errors = []

        valid, message = self.name_validator.validate(client.name)
        if not valid:
            errors.append(message)

        valid, message = self.email_validator.validate(client.email)
        if not valid:
            errors.append(message)

        valid, message = self.phone_validator.validate(client.phone)
        if not valid:
            errors.append(message)

        return errors