# Deploy service

<div align="center">
  <img src="https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExZnFvd3U1ZWtpMzRhY2J6eGVkdDN3dDU1bDNxbTcxY2JobHl6ZGExdSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/opDRL3H2A9iLNuvbOv/giphy.gif" width="270"/>
  <img src="https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExNDE5dXlmZjByZzM5YzMza3kyN2Nnd2hjZGQwcnJlcml0am9keDkxdiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/ThrM4jEi2lBxd7X2yz/giphy.gif" width="270"/>
  <img src="https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExNGgyd2JkNWs5OGJwcTlyYnlhdmtkYjIzdGRtMHR4bHdzcnVlcXFzNyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/po71eupGSJFGZMgcfn/giphy.gif" width="270"/>
</div>



<h6 align="center">
  <a href="#-usage">Documentation</a>
  ·
  <a href="#-deployment">Deployment</a>
  ·
  <a href="#-contributing">Contributing</a>
</h6>

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com/)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0%2B-yellow.svg)](https://www.sqlalchemy.org/)
[![JWT](https://img.shields.io/badge/JWT-Auth-red.svg)](https://jwt.io/)
[![Status](https://img.shields.io/badge/Status-Production%20Ready-green.svg)](https://shields.io)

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
```
## 📦 Project Structure

auth-server/ <br>
├── auth.py <br>
├── database.py <br>
├── models.py <br>
├── main.py <br>
└── requirements.txt <br>


## 🚧 Deployment

### Docker (Recommended)

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "auth:app", "--host", "0.0.0.0", "--port", "8000"]
```
Build and run:

docker build -t auth-server .
docker run -p 8000:8000 -e SECRET_KEY="your-production-key" auth-server


Environment Variables (Production)
Use .env file or environment variables:

SECRET_KEY=your_very_long_random_secret_key_here
DATABASE_URL=postgresql://user:pass@localhost/dbname

Use python-dotenv to load .env automatically in main.py. 

🤝 Contributing
Contributions are welcome! Whether you're fixing bugs, improving documentation, or adding new features like refresh tokens or email verification — please open an issue or PR.

See CONTRIBUTING.md for guidelines.

📄 License
This project is licensed under the MIT License — see LICENSE for details.
```




