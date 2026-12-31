<div align="center">

# Online Store

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square&logo=sqlalchemy&logoColor=white)
![Alembic](https://img.shields.io/badge/Alembic-6BA539?style=flat-square)
![React](https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=flat-square&logo=jsonwebtokens&logoColor=white)

A full-stack e-commerce application for a clothing store with a clean, minimalist design.
Features a RESTful API with JWT authentication, product browsing, cart management, and order creation.

*In development.*

</div>

---

## Installation

### Prerequisites

- Python 3.12+
- Node.js 20.19+ or 22.12+
- PostgreSQL (SSL-enabled for migrations)

### Backend

```bash
git clone https://github.com/reimbourse/website-online-store.git
pip install uv

cd website-online-store/backend
uv sync
```

Create a `.env` file:

```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/online_store
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=30
PROJECT_NAME="Project Name"
DEBUG=True
CORS_ORIGINS=["http://127.0.0.1:5173","http://localhost:5173"]
```

```bash
uv run alembic upgrade head

uv run uvicorn app.main:app --reload
```

API runs at `http://localhost:8000` — docs at `/docs`.

### Frontend

In a new terminal, from the repository root:

```bash
cd frontend

npm install
npm run dev
```

App runs at `http://localhost:5173`.

---

## API

**Auth** — `/api/v1/auth/register` · `/api/v1/auth/login` · `/api/v1/auth/me`

**Products** — `/api/v1/products` · `/api/v1/products/{id}`

**Cart** — `/api/v1/cart` · `/api/v1/cart/items` · `/api/v1/cart/items/{id}`

**Favorites** — `/api/v1/favorites` · `/api/v1/favorites/{id}`

**Orders** — `POST /api/v1/orders`

Cart item quantity is updated with `PATCH /api/v1/cart/items/{id}`.

Protected routes require `Authorization: Bearer <token>`.

---

## Authors

[@reimbourse](https://github.com/reimbourse) — backend &nbsp;·&nbsp; [@Kwinxxx](https://github.com/Kwinxxx) — frontend

---

## License

[WTFPL](http://www.wtfpl.net/)
