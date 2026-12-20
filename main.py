
# ============================================================
# GIANO PROJECT
# MODULE: IDENTITY
# FILE: main.py
#
# Description:
# Test suite for User, DatabaseUsers, Registration,
# Login, JWT, Refresh and Authentication.
# ============================================================


# ========================= IMPORTS ==========================

from types import SimpleNamespace
from datetime import datetime, timezone

from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from core.user import User
from core.password_hasher import password_hasher
from core.token_manager import TokenManager

from database.connection import Base, engine

from Login.database import DatabaseUsers
from Login.login import login_user
from Login.registration import register_user

from api.api_authentication import get_current_user


# ========================= UTILITIES =========================

def print_section(title):
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60)


def print_result(description, message):
    print(f"{description:<35} : {message}")


# ========================= DATABASE ==========================

print_section("GIANO - IDENTITY TEST SUITE")

Base.metadata.create_all(bind=engine)

database = DatabaseUsers()
token_manager = TokenManager()

print_result("Database initialization", "SUCCESS")


# ========================= USER CREATION =====================

print_section("01 - USER CREATION")

user1 = User(
    userid="000",
    username="mario.rossi",
    email="mario@email.com",
    password_hash=password_hasher.hash("supercalifragilisti"),
    first_name="Mario",
    last_name="Rossi",
    role="Administrator",
    is_active=True,
    created_at=datetime.now(timezone.utc)
)

existing_user = database.search_user("mario.rossi")

if existing_user is None:
    database.add_user(user1)
    print_result("User creation", "SUCCESS")
else:
    print_result("User creation", "ALREADY EXISTS")

print_result("Username", user1.username)
print_result("Role", user1.role)


# ========================= USER SEARCH =======================

print_section("02 - USER SEARCH")

user = database.search_user("mario.rossi")

print_result(
    "Search existing user",
    "FOUND" if user else "NOT FOUND"
)

user = database.search_user("utente.inesistente")

print_result(
    "Search missing user",
    "NOT FOUND" if user is None else "FOUND"
)


# ========================= USER LIST =========================

print_section("03 - DATABASE USERS")

for user in database.get_all_users():
    print(
        f"User: {user.get_full_name()} | "
        f"Username: {user.username} | "
        f"Role: {user.role}"
    )


# ========================= REGISTRATION TESTS ================

print_section("04 - REGISTRATION TESTS")

# Test 1 - New registration

user, message = register_user(
    username="mario.verdi",
    email="mario.verdi@email.com",
    password="Giano123!",
    first_name="Mario",
    last_name="Verdi",
    database=database
)

print_result("New registration", message)


# Test 2 - Duplicate username

user2, message2 = register_user(
    username="mario.verdi",
    email="altro@email.com",
    password="Giano123!",
    first_name="Mario",
    last_name="Verdi",
    database=database
)

print_result("Duplicate username", message2)


# Test 3 - Duplicate email

user3, message3 = register_user(
    username="mario.blu",
    email="mario.verdi@email.com",
    password="Giano456!",
    first_name="Mario",
    last_name="Blu",
    database=database
)

print_result("Duplicate email", message3)


# ========================= LOGIN TESTS =======================

print_section("05 - LOGIN TESTS")

test_user = database.search_user("mario.verdi")

if test_user:
    test_user.is_active = True
    database.update_user(test_user)


# Test 1 - Correct credentials

user, tokens, message = login_user(
    username="mario.verdi",
    password="Giano123!",
    database=database
)

print_result("Correct login", message)

if not user or not tokens:
    raise RuntimeError("Login test failed. Cannot continue.")


# Save tokens for subsequent tests

login_tokens = tokens

print_result(
    "Access token generated",
    isinstance(login_tokens["access_token"], str)
)

print_result(
    "Refresh token generated",
    isinstance(login_tokens["refresh_token"], str)
)


# Test 2 - Wrong password

user, tokens, message = login_user(
    username="mario.verdi",
    password="PasswordErrata",
    database=database
)

print_result("Wrong password", message)


# Test 3 - User not found

user, tokens, message = login_user(
    username="utente.inesistente",
    password="Giano123!",
    database=database
)

print_result("User not found", message)


# ========================= REFRESH TESTS =====================

print_section("06 - REFRESH TOKEN TESTS")

refresh_result = token_manager.refresh_tokens(
    login_tokens["refresh_token"]
)

print_result(
    "Refresh token rotation",
    refresh_result.get("message")
)

if not refresh_result.get("success"):
    raise RuntimeError("Refresh token test failed.")

new_access_token = refresh_result["access_token"]
new_refresh_token = refresh_result["refresh_token"]


# Test reuse of old refresh token

reuse_result = token_manager.refresh_tokens(
    login_tokens["refresh_token"]
)

print_result(
    "Old refresh token reuse",
    "BLOCKED" if not reuse_result["success"] else "FAILED"
)


# ========================= AUTHENTICATION TESTS ==============

print_section("07 - AUTHENTICATION TESTS")


def authenticate(token):
    credentials = HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials=token
    )

    return get_current_user(credentials)


# Test 1 - Valid access token

authenticated_user = authenticate(new_access_token)

print_result(
    "Valid access token",
    authenticated_user.username
)


# Test 2 - Refresh token used as access token

try:
    authenticate(new_refresh_token)

    print_result("Refresh token as access", "FAILED")

except HTTPException as error:
    print_result(
        "Refresh token as access",
        f"BLOCKED - HTTP {error.status_code}"
    )


# Test 3 - User not found in database

unknown_user = SimpleNamespace(
    userid="999999",
    role="User"
)

unknown_access_token = token_manager.generate_access_token(
    unknown_user
)

try:
    authenticate(unknown_access_token)

    print_result("Unknown database user", "FAILED")

except HTTPException as error:
    print_result(
        "Unknown database user",
        f"BLOCKED - HTTP {error.status_code}"
    )


# Test 4 - Inactive user

test_user = database.search_user("mario.verdi")

try:

    test_user.is_active = False
    database.update_user(test_user)

    try:
        authenticate(new_access_token)

        print_result("Inactive user", "FAILED")

    except HTTPException as error:
        print_result(
            "Inactive user",
            f"BLOCKED - HTTP {error.status_code}"
        )

finally:

    # Restore original user state

    test_user = database.search_user("mario.verdi")

    if test_user:
        test_user.is_active = True
        database.update_user(test_user)

    print_result("User state restoration", "COMPLETED")


# ========================= FINAL DATABASE ====================

print_section("08 - FINAL DATABASE STATUS")

users = database.get_all_users()

print_result("Total registered users", str(len(users)))

for user in users:
    print(
        f"{user.username:<20} | "
        f"{user.get_full_name():<20} | "
        f"{user.role:<15} | "
        f"Active: {user.is_active}"
    )


# ========================= END ===============================

print_section("GIANO IDENTITY TEST COMPLETED")
