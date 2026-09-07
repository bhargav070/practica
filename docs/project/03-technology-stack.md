# Technology Stack

Only technologies that appear in the running application or first-party scripts. Unused listed dependencies are called out at the bottom.

| Technology | Where it is used | Why it is used | Important files |
| ---------- | ---------------- | -------------- | --------------- |
| React 18 + TypeScript | SPA | UI, routing, forms | `frontend/src/App.tsx`, `frontend/src/pages/**` |
| Vite 5 | Frontend bundler/dev server | Local SPA (not Next.js) | `frontend/vite.config.ts`, `frontend/package.json` |
| React Router 6 | Client routes | Public vs `/app` shell | `frontend/src/App.tsx`, `ProtectedRoute.tsx` |
| TanStack Query | Data fetching/cache | Exams, tests, CA feed | Pages under `frontend/src/pages/` |
| Axios | HTTP client | JWT attach + refresh retry | `frontend/src/lib/api.ts` |
| Tailwind CSS + Radix/shadcn | Styling/components | UI kit | `frontend/src/components/ui/**` |
| Recharts | Dashboard charts | Accuracy trend | `frontend/src/pages/app/Dashboard.tsx` |
| Zod / react-hook-form | Forms (available) | Validation in UI kit | `frontend/package.json`; signup uses local state more than RHF |
| FastAPI + Uvicorn | HTTP API | REST backend | `backend/app/main.py` |
| Pydantic Settings | Config | Env-driven settings | `backend/app/core/config.py` |
| SQLAlchemy 2 | ORM | All persistent models | `backend/app/shared/models.py`, `database.py` |
| PostgreSQL 16 | Database | Source of truth | `docker-compose.yml`, `DATABASE_URL` |
| Alembic | Migrations | Schema versions | `backend/alembic/versions/` |
| psycopg2 | DB driver | Postgres connectivity | `backend/requirements.txt` |
| python-jose (JWT) | Auth tokens | Access, refresh, email-verify | `backend/app/core/security.py`, `deps.py` |
| passlib (pbkdf2_sha256 + bcrypt) | Passwords | Hash/verify | `backend/app/core/security.py` |
| Redis | OTP TTL store | Signup OTP; fallback to memory | `backend/app/auth/email_otp.py` |
| Razorpay SDK | Payments | Orders/signature when keys exist | `backend/app/billing/` |
| httpx | HTTP from backend | Google token exchange, Resend | `oauth_google.py`, `email_otp.py` |
| Docker Compose | Local infra | API + Postgres + Redis + nginx | `docker-compose.yml` |
| nginx | Local reverse proxy | Port 9080 → backend | `nginx/default.conf` |
| Vitest | Frontend test runner | Placeholder test only | `frontend/src/test/example.test.ts` |
| Pytest + TestClient | Backend tests | Health check only | `backend/tests/test_health.py` |
| deep-translator | Offline/script Hindi banks | Seed-time translation, not request path | `backend/scripts/generate_hi_bank.py` (script) |
| xml.etree + urllib | CA ingest | Parse RSS/Atom | `backend/app/workers/current_affairs_ingest.py` |

## Entitlement / product logic (not a vendor)

| Piece | Role | Files |
| ----- | ---- | ----- |
| Entitlements | Free vs paid vs premium vs GK full-free | `backend/app/core/entitlements.py` |
| Exam timing / mocks | Seconds per question, mock templates | `backend/app/core/exam_patterns.py` |
| XP / stars | Derived from attempts | `backend/app/users/xp.py` |
| Streaks | IST calendar day | `backend/app/services/streak.py` |

## Present in requirements but not used as a runtime subsystem

| Package | Observation |
| ------- | ----------- |
| `structlog` | Not imported under `backend/app/` |
| `faker` | Seed/dev convenience; not a production service |
| Redis (general cache) | Configured in Compose; **OTP only** in application code |
| `AdminUser` table | Model exists; admin routes do not authenticate against it |

## Explicitly not in the running stack

- Next.js (root README is stale).
- OpenAI / Anthropic / any LLM SDK in the API request path.
- Celery, RQ, or a job queue (CA ingest is a CLI module).
- Cloudflare R2 / CDN for notes (plan only).
- Kubernetes / cloud deployment manifests beyond local Compose.
