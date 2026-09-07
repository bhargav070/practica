# Practica

Exam-preparation web app for Indian competitive exams (currently **UPSC CSE Prelims-style MCQs** and **SSC CGL**), plus a shared **General Knowledge** hub and a **current-affairs** reading desk (article metadata and links, not full article bodies).

This repository is a **local MVP**: students can sign in, pick a catalogue, practice timed MCQs, read chapter notes, track progress, and (in development) check out via Razorpay or a mock payment provider. It is **not** a production-deployed public product yet.

Older planning documents still use the name **UPSC Practice AI**. The product name in the running UI is **Practica**.

## Features (implemented)

- Email/password auth with JWT access + refresh tokens; optional Google OAuth when keys are set
- Exam catalogues: UPSC, SSC CGL; shared GK catalogue (`gk`)
- Topic practice, timed tests, submit/review, mock tests, target-practice missions
- Chapter notes (JSON blocks; highlights stored in the browser)
- Dashboard analytics, streaks, and XP
- Hindi bilingual question fields (coverage depends on seed/sync scripts)
- Billing checkout (Razorpay when keys exist; otherwise a **mock** provider)
- Current-affairs desk: featured/recent **links** and an RSS ingest worker for metadata

Planning docs in `docs/` describe a larger product vision. Treat `docs/project/` as the description of **what the code actually does**.

## Tech stack

| Layer | Technology |
| ----- | ---------- |
| Frontend | React 18, TypeScript, Vite 5, React Router 6, TanStack Query, Axios, Tailwind + shadcn/ui |
| Backend | FastAPI, SQLAlchemy, Alembic migration files, Pydantic Settings |
| Database | PostgreSQL 16 |
| Cache | Redis (OTP storage; in-memory fallback if Redis is down) |
| Payments | Razorpay SDK (optional) |
| Local infra | Docker Compose + nginx reverse proxy to the API |

There is **no Next.js app** in this repo. The SPA is `frontend/` (Vite).

## High-level architecture

```
Browser (Vite SPA, typically :8080)
  │  Axios + Bearer JWT (localStorage)
  ▼
FastAPI  (/api/v1/*, :8000)
  ├── PostgreSQL
  ├── Redis (OTP)
  ├── Razorpay (optional) / mock checkout
  └── RSS ingest worker (CLI; metadata + URLs only)

Docker Compose (local):
  postgres :5432
  redis    :6379
  backend  :8000
  nginx    :9080  → proxies to the backend (does not serve the SPA)
```

## Repository structure

```text
practica/
├── backend/            FastAPI app, seeds, scripts, pytest
├── frontend/           Vite + React SPA
├── docs/               Planning docs + implementation notes (docs/project/)
├── nginx/              Compose nginx config (API proxy on :9080)
├── docker-compose.yml
└── README.md
```

## Local setup

### Prerequisites

- Docker (for Postgres, Redis, and the API container), **or** Python 3.12+ and a local Postgres/Redis
- Node.js 18+ (for the frontend)

### Environment files

Copy examples (do not commit real `.env` files):

```bash
copy backend\.env.example backend\.env
copy frontend\.env.example frontend\.env
```

On macOS/Linux use `cp` instead of `copy`.

- Backend: `backend/.env.example` — database URL, JWT secret, Razorpay, Google OAuth, email provider
- Frontend: `frontend/.env.example` — `VITE_API_URL=http://localhost:8000/api/v1`

### Run with Docker (API + Postgres + Redis)

From the repository root:

```bash
docker compose up --build
```

- API: `http://localhost:8000`
- Health: `http://localhost:8000/health`
- nginx proxy to the API: `http://localhost:9080`

Compose sets `AUTO_CREATE_TABLES=1` for local schema creation. Migration **files** live under `backend/alembic/versions/`; a full Alembic runtime config (`alembic.ini`) is not present in this repo.

Seed data (after containers are up):

```bash
docker compose exec backend python scripts/seed.py
docker compose exec backend python scripts/seed_ssc_cgl.py
docker compose exec backend python scripts/seed_gk.py
```

See `backend/README.md` for Hindi banks, append-only question loads, and the current-affairs ingest worker.

### Frontend (Vite, outside Compose)

```bash
cd frontend
npm install
npm run dev
```

The dev server listens on **port 8080**. Open `http://localhost:8080`.

### Backend without Docker

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Point `DATABASE_URL` and `REDIS_URL` in `backend/.env` at your local services.

### Tests

```bash
cd backend
pytest
```

```bash
cd frontend
npm test
```

Coverage is minimal today (API health check; a placeholder frontend test).

## Demo account (local / non-production)

On API startup when the environment is not production, a tester account is ensured:

| Field | Value |
| ----- | ----- |
| Email | `demo@practica.app` |
| Password | `Demo@12345` |

## API documentation

- Live OpenAPI: `http://localhost:8000/docs` when the API is running
- Implementation-oriented endpoint notes: `docs/project/06-api-documentation.md`
- Older contract draft: `docs/03-API-Spec.md` (may lag the running code)

## Deployment

There is **no production host or CI** in this repository yet. `docker-compose.yml` is for **local** infrastructure. The nginx service proxies to the backend only; host the Vite SPA separately (or add a static/nginx setup later). Before any public deploy, rotate `JWT_SECRET_KEY`, disable the demo account in production, protect admin routes, and set real payment/OAuth/email secrets.

## Documentation

| Path | Purpose |
| ---- | ------- |
| `docs/project/` | What the running system actually does |
| `docs/01-PRD.md` and related | Product/planning (larger vision) |
| `backend/README.md` | Seeds, bilingual pipeline, payments setup |
| `frontend/README.md` | SPA scripts |

## License

No license file is included yet. All rights reserved unless you add one before publishing.
