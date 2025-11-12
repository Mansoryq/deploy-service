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
```
## 📦 Project Structure

auth-server/
├── auth.py 
├── database.py 
├── models.py 
├── main.py 
└── requirements.txt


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




