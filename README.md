# Deploy service

<div align="center">
  <img src="https://github.com/user-attachments/assets/6d4dacc8-ddf5-445b-a595-80f83befd626" width="270"/>
  <img src="https://github.com/user-attachments/assets/69c6d660-54c9-42aa-bac4-22bb19749e4b" width="270"/>
  <img src="https://github.com/user-attachments/assets/93f5dfda-cf6f-4e24-ae07-11e03be27f7a" width="270"/>
</div>

<div align="center">
  <img src="https://github.com/user-attachments/assets/b7279508-d63e-4546-8cba-c69c7bf16c47" width="270"/>
  <img src="https://github.com/user-attachments/assets/434187eb-3449-472b-b443-03140b7c9a9f" width="270"/>
  <img src="https://github.com/user-attachments/assets/94cab1c6-0980-45c5-a6a1-8781f536a2ef" width="270"/>
</div>

<h6 align="center">
  <a href="#-usage">Documentation</a>
  ·
  <a href="#-deployment">Deployment</a>
  ·
  <a href="#-contributing">Contributing</a>
</h6>

<div align="center">
  <img src="https://github.com/user-attachments/assets/6d4dacc8-ddf5-445b-a595-80f83befd626" alt="Python"/>
  <img src="https://github.com/user-attachments/assets/69c6d660-54c9-42aa-bac4-22bb19749e4b" alt="FastAPI"/>
  <img src="https://github.com/user-attachments/assets/93f5dfda-cf6f-4e24-ae07-11e03be27f7a" alt="SQLAlchemy"/>
</div>

A secure, production-ready authentication server built with **FastAPI**, **SQLAlchemy**, and **JWT**. Provides user registration, login, and protected route access using OAuth2 Password Flow with Bearer tokens.

## 🚀 Features

- ✅ **Secure password hashing** using bcrypt
- ✅ **JWT-based authentication** with configurable token expiration
- ✅ **HTTP Bearer token** security via `HTTPBearer`
- ✅ **Database-backed user storage** with SQLAlchemy ORM
- ✅ **Automatic session validation** on protected endpoints
- ✅ **Standardized error responses** with HTTP status codes
- ✅ **Type-safe** with full Python type hints

## 🔐 Authentication Flow

1. Client sends `POST /login` with `username` and `password`
2. Server verifies credentials against database
3. If valid, server issues a signed JWT access token
4. Client includes token in `Authorization: Bearer <token>` header for protected requests
5. Server validates token signature and extracts user ID to authorize access

## 🛠️ Usage

### Prerequisites

- Python 3.8+
- PostgreSQL / MySQL / SQLite (configured in `database.py`)
- `pip install fastapi uvicorn python-dotenv passlib[bcrypt] python-jose[cryptography] sqlalchemy`

### Setup

1. Replace `SECRET_KEY` in your environment (never commit to version control):

```bash
export SECRET_KEY="your-super-secret-key-here"
