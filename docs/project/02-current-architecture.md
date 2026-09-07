# Current Architecture

**Source of truth:** `backend/app/` and `frontend/src/`.  
**Not deployed as a public product.** Local Docker Compose runs API + Postgres + Redis + nginx; the SPA is started separately with Vite.

## Text diagram (actual)

```
Browser (Vite React SPA, typically :8080)
  │  Axios + Bearer JWT (localStorage)
  │  React Query
  ▼
FastAPI  (/api/v1/*, :8000)
  │
  ├── PostgreSQL  (source of truth: users, catalogues, tests, CA metadata)
  ├── Redis       (OTP storage only; in-memory fallback if Redis is down)
  ├── Razorpay    (optional; mock provider if keys missing)
  ├── Google OAuth (optional; authorization-code exchange)
  ├── Email       (console | SMTP | Resend for signup OTP)
  └── RSS feeds   (manual/cron worker: PIB, PRS, DTE, UN, WHO, IMF, ISRO)
        └── writes current_affairs_items (title/summary/url only)

Docker Compose (local):
  postgres :5432
  redis    :6379
  backend  :8000
  nginx    :9080  → proxies ALL traffic to backend (does not serve the SPA)
```

There is **no Next.js app** in this repository. The frontend is `frontend/` (Vite 5 + React 18 + React Router 6).

## Frontend architecture

**Stack:** React 18, TypeScript, Vite, React Router, TanStack Query, Axios, Tailwind + shadcn/ui (Radix).

**Entry:** `frontend/src/main.tsx` → `App.tsx`.

**Routing** (`frontend/src/App.tsx`):

- Public: `/`, `/login`, `/signup`, `/login/google/callback`, `/pricing`.
- Protected `/app/*` wrapped in `ProtectedRoute` + `AppShell`.
- App routes: dashboard, exams, subjects, topics, practice, results, notes, notes hub, GK, current affairs, mocks, target practice, analytics, profile.

**State:**

- Auth: `AuthProvider` — access/refresh tokens in `localStorage` (`practica_access_token`, `practica_refresh_token`).
- Selected exam: `localStorage` key `practica_selected_exam_code` (default `upsc`). GK uses a hard-coded `exam_code=gk` on its page; it is not in the exam switcher.
- Test answers: React component state only until `POST /tests/{id}/submit`.
- Note highlights: `localStorage` per topic id.

**API client:** `frontend/src/lib/api.ts` — Axios instance, 401 interceptor that calls `POST /auth/refresh` and retries once.

**Responsibility:** presentation, timers, leave-test confirmation, checkout UX, no scoring logic on the client (score comes from the API).

## Backend architecture

**Stack:** FastAPI, SQLAlchemy 2 mapped models, PostgreSQL via `psycopg2`, Alembic migrations, Pydantic settings.

**Entry:** `backend/app/main.py`.

On startup:

- Optionally `Base.metadata.create_all` if `AUTO_CREATE_TABLES=1`.
- `ensure_*_schema` helpers add missing columns/tables in non-production.
- In non-production, ensures demo user `demo@practica.app`.

Routers mounted under `/api/v1`:

| Module | Prefix / routes | Role |
| ------ | --------------- | ---- |
| `app.auth.router` | `/auth` | OTP, signup, login, refresh, logout, Google |
| `app.users.router` | `/me` | Profile + XP |
| `app.modules.exams.router` | `/exams` | Catalogue list with access levels |
| `app.modules.subjects.router` | `/subjects` | Subjects + progress |
| `app.modules.topics.router` | `/subjects/{id}/topics` | Chapters + progress |
| `app.modules.notes.router` | `/notes`, subject/topic notes | Notes |
| `app.modules.tests.router` | `/tests/create`, `/create-mock`, `/mocks` | Generate tests |
| `app.tests.router` | `/tests/id/{id}`, `/{id}/submit`, history, attempts | Load/submit |
| `app.modules.target_practice.router` | `/target-practice` | Mission plans |
| `app.modules.current_affairs.router` | `/current-affairs` | Feed |
| `app.analytics.router` | `/analytics` | Overview, weak topics, progress |
| `app.billing.router` | `/billing` | Plans, checkout, webhook |
| `app.admin.router` | `/admin` | Question CRUD (**no auth**) |
| `app.exams.router` | `/legacy/*` | Older unauthenticated catalogue reads |

Health: `GET /health`, `GET /health/db` (no `/api/v1` prefix).

**ORM:** Almost all tables live in one file: `backend/app/shared/models.py`. Module-level `models.py` files under `app/modules/*` exist but the live schema is the shared models file.

**Workers:** `python -m app.workers.current_affairs_ingest` — not a Celery/RQ queue. It is a one-shot script.

## Database architecture

PostgreSQL database name in Compose: `upsc_practice_ai`.

Hierarchy:

```
exams
  └── subjects
        ├── topics
        │     └── topic_notes (1:1)
        └── questions (subject_id + topic_id)

users
  ├── refresh_tokens
  ├── user_exam_entitlements → exams
  ├── tests → test_attempts → attempt_answers
  ├── analytics_snapshots
  ├── subscriptions, payments, checkout_sessions
  └── target_practice_plans

current_affairs_items, current_affairs_sources   (not user-scoped)
```

Details: `04-database-and-data-model.md`.

## Authentication architecture

1. Signup: OTP stored in Redis (hashed) → verification JWT (`type=email_verify`) → `POST /auth/signup` creates user + refresh row.
2. Login: verify password (pbkdf2_sha256 / bcrypt) → access JWT + refresh JWT stored in `refresh_tokens`.
3. Requests: `Authorization: Bearer <access>`; `get_current_user` decodes JWT, loads active `User`.
4. Refresh: rotating refresh (old row `is_revoked=true`).
5. Frontend logout: **clears localStorage only**; does not call `POST /auth/logout` unless something else does.

Authorization is **entitlement-based**, not role-based for students. See `app/core/entitlements.py`.

## API communication

- Base URL: `VITE_API_URL` (default `http://127.0.0.1:8000/api/v1`).
- CORS: configured origins plus a localhost regex.
- Security headers on `/api/v*` responses: `X-Frame-Options`, `nosniff`, `no-store`, etc.

## Important data flows

### Practice attempt

```
UI Topics/GK
  → POST /tests/create  (sample unseen questions, persist Test.question_ids)
  → navigate /app/practice/:testId
  → GET /tests/id/:id   (reload paper)
  → client timer; answers in memory
  → POST /tests/{id}/submit
       → TestAttempt + AttemptAnswer
       → score = correct_count; weak topics if accuracy < 60%
       → AnalyticsSnapshot (unless target_set)
       → streak update (IST calendar day)
  → /app/results/:attemptId  via GET /tests/attempts/:id
```

### Current affairs

```
Optional cron: RSS ingest worker
  → insert unique URLs into current_affairs_items
SPA: GET /current-affairs
  → items + featured + sources
User clicks url → leaves the app (external site)
```

No per-user CA state is written.

### Billing

```
POST /billing/checkout/create  → CheckoutSession + Razorpay/mock order
Client Checkout / mock-confirm
POST /billing/checkout/verify or webhook
  → Payment + entitlement (user_exam_entitlements or premium_all_exams)
```

## External services

| Service | Used when | Failure mode |
| ------- | --------- | ------------ |
| PostgreSQL | Always | `/health/db` 503 |
| Redis | OTP | In-process dict fallback |
| Razorpay | Keys set | Mock provider |
| Google OAuth | Client id/secret set | Login button errors |
| SMTP / Resend | `EMAIL_PROVIDER` | Console logs OTP in dev |
| RSS endpoints | Ingest worker | Feed skipped, others continue |

`redis` is **not** used as a general API cache. `structlog` is in `requirements.txt` but unused in `app/`.

## Deployment architecture

**Implemented locally:** `docker-compose.yml` (backend, postgres, redis, nginx). Backend `Dockerfile` runs uvicorn.

**Not implemented:** frontend container, production HTTPS, CI/CD, hosted environment, object storage/CDN for notes.

Nginx on `:9080` proxies `/` and `/api/` to the FastAPI process, so it does **not** currently serve the Vite SPA. Local frontend is `npm run dev` in `frontend/`.
