# SOLID FastAPI Backend Starter

A clean, **production-ready FastAPI starter template** built with **SOLID principles**, **SQLAlchemy ORM**, and **Alembic** migrations.
This template is designed for **extensibility** – you can add new modules (e.g., `Product`, `Vendor`, `Asset`) by simply duplicating the `Item` module.

---

## Project Structure

```
app/
 ├── api/
 │    ├── routes/         # Route handlers (controllers)
 │    │     ├── auth.py
 │    │     ├── user.py
 │    │     └── item.py
 │    └── dependencies.py # Dependency injection setup
 ├── core/
 │    ├── config.py       # Settings & environment variables
 │    ├── db.py           # Database & session setup
 │    └── security.py     # Password hashing & auth helpers
 ├── services/            # Business logic (Service Layer)
 │    ├── user_service.py
 │    └── item_service.py
 ├── repositories/        # Data access layer (Repository Pattern)
 │    ├── user_repository.py
 │    └── item_repository.py
 ├── models/              # SQLAlchemy models (DB tables)
 │    ├── base.py
 │    ├── user.py
 │    └── item.py
 ├── schemas/             # Pydantic schemas (validation/serialization)
 │    ├── user_schema.py
 │    └── item_schema.py
 └── main.py              # FastAPI entrypoint

requirements.txt
alembic/                 # Migration folder (create with `alembic init`)
```

---

## Installation

### Clone repository

```bash
git clone https://github.com/your-username/solid-fastapi-backend.git
cd solid-fastapi-backend
```

### Create virtual environment & install dependencies

```bash
python -m venv venv
source venv/bin/activate   # On Linux / Mac
venv\\Scripts\\activate    # On Windows

pip install -r requirements.txt
```

### Setup database

Edit `.env` or `app/core/config.py`:

```env
DATABASE_URL=postgresql+psycopg2://user:password@localhost/dbname
```

Run Alembic migrations:

```bash
alembic init alembic
alembic revision --autogenerate -m "initial migration"
alembic upgrade head
```

---

## Run the app

```bash
uvicorn app.main:app --reload
```

App will be available at:
[http://127.0.0.1:8000](http://127.0.0.1:8000)

Docs:

* Swagger UI → `/docs`
* ReDoc → `/redoc`

---

## Example Endpoints

### Create Item

```http
POST /items/
{
  "name": "Laptop",
  "description": "Developer machine"
}
```

### Get Item

```http
GET /items/1
```

---

## SOLID Principles Applied

* **S**ingle Responsibility → Routes, Services, Repositories separated
* **O**pen/Closed → Easily extend by duplicating modules
* **L**iskov Substitution → Repositories follow interfaces
* **I**nterface Segregation → Smaller, focused repository classes
* **D**ependency Inversion → Services injected via `Depends(get_service)`