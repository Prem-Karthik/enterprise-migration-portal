import re


class PhoneValidator:

    def validate(self, phone):

        if phone is None:
            return False, "Phone number is required."

        # Remove spaces, dashes and brackets
        cleaned_phone = re.sub(r"[()\-\s]", "", phone)

        if not cleaned_phone.isdigit():
            return False, "Phone number must contain only digits."

        if len(cleaned_phone) != 10:
            return False, "Phone number must contain exactly 10 digits."

        return True, ""