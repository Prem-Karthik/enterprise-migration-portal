class NameValidator:

    def validate(self, name):

        if name is None:
            return False, "Name is required."

        name = name.strip()

        if len(name) == 0:
            return False, "Name is required."

        if len(name) < 2:
            return False, "Name must contain at least 2 characters."

        return True, ""