from werkzeug.security import check_password_hash

from app.repositories.user_repository import UserRepository


class AuthenticationService:

    def __init__(self):
        self.user_repository = UserRepository()

    def authenticate(self, username, password):

        user = self.user_repository.find_by_username(username)

        if user is None:
            return False

        return check_password_hash(
            user.password_hash,
            password
        )