# Practica — database reference

PostgreSQL is the source of truth. The app uses SQLAlchemy models in `backend/app/shared/models.py`; apply schema changes with Alembic (`backend/alembic/versions/`).

## Core hierarchy

- **exams** — One row per catalogue (`code` unique, e.g. `upsc`).
- **subjects** — Belongs to `exams`; `order` controls display ordering.
- **topics** — Belongs to `subjects`; `order` controls display ordering.
- **questions** — Belongs to `subjects` and `topics`; holds stem, four options, `correct_option`, `explanation`.
- **current_affairs_items** / **current_affairs_sources** — Discovery feed for `/app/current-affairs` (titles, summaries, outbound URLs only). Shared GK catalogue is `exams.code = gk`.

## Authentication & users

- **users**
  - `password_hash` nullable for Google-only accounts.
  - `oauth_provider` / `oauth_subject` — Google linkage (expandable to other providers).
  - `premium_all_exams` — When true, user may access every `exams` row (SKU “Premium / all catalogues”, ₹1500).
- **refresh_tokens** — Rotating refresh tokens for JWT sessions.
- **user_exam_entitlements** — `(user_id, exam_id)` unique; grants **paid** single-catalogue access (SKU “Paid / single exam”, ₹500). Multiple purchases add multiple rows. Free-tier peek access does **not** create entitlement rows — it uses `FREE_TIER_EXAM_CODES` with subject/chapter/mock limits.

### Tier access summary

| Tier | How granted | Practice | Mocks | Missions | Notes | Other exams |
|------|-------------|----------|-------|----------|-------|-------------|
| Free | Signup / Google (default) | 2 subjects, top 3 chapters on free-tier exam(s) | 1 per free-tier exam | Create plan only | All | Visible, locked |
| Paid | `exam_single` purchase(s) | Full for entitled exam(s) | Unlimited on entitled | Exercise sets on entitled | All | Locked unless purchased |
| Premium | `exam_all` purchase | Full all catalogues | Unlimited | Exercise all | All | Unlocked |

Signup requires email OTP (`POST /auth/otp/send` → verify → free signup or paid checkout). Google OAuth skips OTP (Google verifies email).

See `05-Payment-Gateway.md` for Razorpay flow and `06-Notes-CDN-Plan.md` for serving static notes via CDN.

## Attempts & analytics

- **tests** — Generated paper for one user (`question_ids` JSON, optional `topic_id`/`topic_ids` for filters).
- **test_attempts** — One row per submission; stores score aggregates.
- **attempt_answers** — Per-question selections and correctness.
- **analytics_snapshots** — Rolling snapshot emitted after submits (overall accuracy placeholder, weak topic ids).

## Billing (MVP)

- **subscriptions** — Last known plan slug (`exam_single`, `exam_all`, …) for UI/state.
- **checkout_sessions** — Pending signup/purchase checkouts (Razorpay order id, hashed password for signup, status machine).
- **payments** — Captured ledger in paise; `provider` is `razorpay` or `mock`; unique-ish by `provider_payment_id` for idempotency.

See `05-Payment-Gateway.md` for the Razorpay Orders → Checkout → verify/webhook flow.

## Configuration vs data

Environment-driven behaviour (see `backend/app/core/config.py`):

- **`FREE_TIER_EXAM_CODES`** / **`SIGNUP_GRANT_EXAM_CODES`** — Comma-separated `exams.code` values free users may peek (limited subjects/chapters/mocks). Example: `upsc`.
- **`DEV_BYPASS_ENTITLEMENTS`** — If true, entitlement checks succeed for every catalogue (development only).
- **`SKU_EXAM_SINGLE_PAISE` / `SKU_EXAM_ALL_PAISE`** — ₹500 / ₹1500 defaults.
- **`GOOGLE_OAUTH_CLIENT_ID` / `GOOGLE_OAUTH_CLIENT_SECRET`** — Google login.
- **`EMAIL_PROVIDER`** — `console` | `smtp` | `resend` for signup OTP delivery.

## Operational checklist

1. Run migrations: `alembic upgrade head` (from backend, with Alembic env configured).
2. Seed content: `python seed_upsc_data.py` (creates UPSC exam, subjects, Polity topics).
3. Populate questions: existing `backend/scripts/seed.py` generates synthetic questions tied to subjects/topics.
4. Ensure Google OAuth secrets and redirect URIs match the SPA (`/login/google/callback`).

## Content protection stance

Screenshots/downloads cannot be fully prevented in-browser. Mitigations implemented:

- API security headers (`X-Frame-Options`, `Cache-Control`, etc.).
- No bulk question export endpoints.
- Frontend copy/context-menu deterrence inside the runner.

For audits, watermark user ids in payloads or logs if required.
