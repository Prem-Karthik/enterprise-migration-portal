class Client:

    def __init__(
        self,
        name,
        email,
        phone
    ):
        self.name = name.strip()
        self.email = email.strip()
        self.phone = phone.strip()

    def __repr__(self):
        return (
            f"Client("
            f"name='{self.name}', "
            f"email='{self.email}', "
            f"phone='{self.phone}')"
        )