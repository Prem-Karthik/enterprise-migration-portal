from app.repositories.user_repository import UserRepository

repository = UserRepository()

user = repository.find_by_username("admin")

if user:
    print(user.username)
else:
    print("User not found")