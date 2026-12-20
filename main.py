
# ============================================================
# GIANO PROJECT
# MODULE: IDENTITY
# FILE: main.py
#
# Description:
# Test environment for User, DatabaseUsers,
# Registration and Login.
# ============================================================


# ========================= IMPORTS ==========================

from core.user import User
from core.password_hasher import password_hasher
from database.connection import Base, engine

from Login.database import DatabaseUsers
from Login.login import login_user
from Login.registration import register_user

from datetime import datetime, timezone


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

print_result("Full name", user1.get_full_name())
print_result("Username", user1.username)
print_result("Role", user1.role)


# ========================= USER SEARCH =======================

print_section("02 - USER SEARCH")

user = database.search_user("mario.rossi")

if user:
    print_result("Search existing user", user.get_full_name())
else:
    print_result("Search existing user", "NOT FOUND")

user = database.search_user("utente.inesistente")

if user:
    print_result("Search missing user", "FOUND")
else:
    print_result("Search missing user", "NOT FOUND")

print_result(
    "User exists",
    str(database.search_user("mario.rossi") is not None)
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

print_result("Test 1 - New registration", message)


# Test 2 - Duplicate username

user2, message2 = register_user(
    username="mario.verdi",
    email="altro@email.com",
    password="Giano123!",
    first_name="Mario",
    last_name="Verdi",
    database=database
)

print_result("Test 2 - Duplicate username", message2)


# Test 3 - Duplicate email

user3, message3 = register_user(
    username="mario.blu",
    email="mario.verdi@email.com",
    password="Giano456!",
    first_name="Mario",
    last_name="Blu",
    database=database
)

print_result("Test 3 - Duplicate email", message3)


# ========================= LOGIN TESTS =======================

print_section("05 - LOGIN TESTS")


# Reset test user to active state
# This makes the test suite repeatable.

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

print_result("Test 1 - Correct login", message)

if user:
    print(f"Welcome, {user.get_full_name()}!")
    print_result(
        "Access token",
        isinstance(tokens["access_token"], str)
    )
    print_result(
        "Refresh token",
        isinstance(tokens["refresh_token"], str)
    )


# Test 2 - Wrong password

user, tokens, message = login_user(
    username="mario.verdi",
    password="PasswordErrata",
    database=database
)

print_result("Test 2 - Wrong password", message)


# Test 3 - User not found

user, tokens, message = login_user(
    username="utente.inesistente",
    password="Giano123!",
    database=database
)

print_result("Test 3 - User not found", message)


# Test 4 - Inactive user

inactive_user = database.search_user("mario.verdi")

if inactive_user:

    inactive_user.is_active = False
    database.update_user(inactive_user)

    user, tokens, message = login_user(
        username="mario.verdi",
        password="Giano123!",
        database=database
    )

    print_result("Test 4 - Inactive user", message)

else:
    print_result("Test 4 - Inactive user", "USER NOT FOUND")


# ========================= FINAL DATABASE ====================

print_section("06 - FINAL DATABASE STATUS")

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
