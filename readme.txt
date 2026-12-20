# GIANO Project

**Modular Business Management Platform**

GIANO is a modular, reusable business platform designed to provide a common software core that can be configured and deployed for different customers and business environments.

The project follows a backend-first development approach, with a Python-based architecture designed to support future extensions, integrations and alternative technology choices.

## 1. Project Vision

The main objective of GIANO is to develop a reusable software core that can be deployed across multiple customer environments without duplicating the underlying business logic.

The platform is conceptually divided into three main areas:

- **Core:** shared infrastructure and common business logic.
- **Administration:** configuration and management functions for the service provider or customer administrator.
- **Service:** operational functionalities made available to end users.

The architecture aims to separate business logic from infrastructure and implementation technologies, allowing individual components to evolve independently.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.11 |
| Backend framework | FastAPI |
| ORM | SQLAlchemy |
| Database (current) | SQLite |
| Password hashing | pwdlib |
| Authentication | JWT / PyJWT |
| Configuration | python-dotenv |
| API documentation | Swagger / OpenAPI |
| Version control | Git / GitHub |

The current implementation uses SQLite for development. The persistence layer is designed to allow a future migration to another relational database, such as PostgreSQL.

## 3. Project Structure

```text
Giano_Project/
│
├── api/
│   └── server.py
│
├── core/
│   ├── customer.py
│   ├── password_hasher.py
│   ├── user.py
│   ├── token_manager.py
│   └── refresh_token.py
│
├── database/
│   └── connection.py
│
├── Login/
│   ├── database.py
│   ├