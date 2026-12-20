from Login.database import DatabaseUsers, DatabaseRefreshTokens
from core.password_hasher import password_hasher
from core.token_manager import TokenManager


def login_user(username, password, database: DatabaseUsers):

    user = database.search_user(username)

    if user is None:
        return None, None, "User not found"

    if not password_hasher.verify(password, user.password_hash):
        return None, None, "Wrong password"

    if not user.is_active:
        return None, None, "User inactive"

    if user.role not in ("Administrator", "Customer"):
        return None, None, "User not authorized"

    token_manager = TokenManager()
    access_token = token_manager.generate_access_token(user)
    refresh_jwt,refresh_record = token_manager.generate_refresh_token(user)
    drt =DatabaseRefreshTokens()
    drt.add_refresh_token(refresh_record)
    tokens = {
        "access_token": access_token,
        "refresh_token": refresh_jwt
    }
    

    return user, tokens, "Login successful"