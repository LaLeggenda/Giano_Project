from Login.database import DatabaseUsers
from core.password_hasher import password_hasher


def login_user(username, password, database: DatabaseUsers):

    user = database.search_user(username)

    if user is None:
        return None, "User not found"

    if not password_hasher.verify(password, user.password_hash):
        return None, "Wrong password"

    if not user.is_active:
        return None, "User inactive"

    if user.role not in ("Administrator", "Customer"):
        return None, "User not authorized"

    return user, "Login successful"