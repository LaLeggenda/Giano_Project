from core.user import User
from Login.database import DatabaseUsers
from datetime import datetime, timezone
from pwdlib import PasswordHash
from uuid import uuid4
from core.password_hasher import password_hasher


def register_user(username, email, password,
                  first_name, last_name, database):

    user = database.search_user(username)
   # print("DEBUG username:", username, user)
   # Controllo username
    if user is not None:
        return None, "Username already registered"
    usermail = database.search_email(email)
   # print("DEBUG usermail:", usermail, user)
    # Controllo email
    if usermail is not None:
        return None, "Email already registered"

    # Generazione identificativo
    userid = str(uuid4())

    # Hash password
    password_hash = password_hasher.hash(password)

    # Impostazione valori iniziali
    role = "Customer"
    is_active = True
    created_at = datetime.now(timezone.utc)


    user= User(userid, username, email, password_hash, first_name, last_name, role, is_active, created_at)
    database.add_user(user)

    return user, "Registration successful"