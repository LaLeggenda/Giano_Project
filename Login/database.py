
from core.user import User


class DatabaseUsers:

    def __init__(self):
        self.__users = {}

    def add_user(self, user: User):
        if not isinstance(user, User):
            raise TypeError("User object required")

        if user.username in self.__users:
            raise ValueError("User already registered")

        self.__users[user.username] = user

    def search_user(self, username: str) -> User | None:
        return self.__users.get(username)

    def delete_user(self, username: str) -> bool:
        if username not in self.__users:
            return False

        del self.__users[username]
        return True

    def get_all_users(self) -> list[User]:
        return list(self.__users.values())

    def user_exists(self, username: str) -> bool:
        return username in self.__users
    
    def search_email(self, email: str) -> User | None:

        for user in self.__users.values():
            if user.email.lower() == email.lower():
                return user

        return None