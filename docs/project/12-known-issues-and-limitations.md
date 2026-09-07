# Known Issues and Limitations

This list is for development and interviews. It is not exhaustive.

---

## Security

- **`/admin/questions/create|import|patch` has no authentication.** Anyone who can reach the API can insert or edit the question bank. `AdminUser` is unused.
- **JWT in `localStorage`.** XSS can steal access and refresh tokens.
- **SPA logout does not revoke refresh tokens.**
- **Default `JWT_SECRET_KEY`** and **demo account** (`demo@practica.app` / `Demo@12345`) auto-created when `ENVIRONMENT != production`.
- **`debug_otp` returned** when `EMAIL_PROVIDER=console`.
- **No rate limiting** on login or OTP.
- **`GET /legacy/*` unauthenticated** catalogue dump.
- **`GET /tests/mocks` unauthenticated** (low sensitivity; still inconsistent).
- **CORS regex** allows any localhost port (fine for dev, not a prod policy).
- Content protection is UI deterrence only.

---

## Incomplete / inconsistent product

- Root `README.md` claims Next.js 15; the app is Vite + React.
- FastAPI title still “UPSC Practice AI API”.
- Planning PRD features (AI generation, subscriptions-as-Duolingo, etc.) are **not** the MVP.
- GK question/notes completeness: build plan still had authoring **in progress**.
- Hindi coverage depends on seed/sync scripts; empty `*_hi` fields possible.
- Topic `difficulty` in API is hard-coded `"medium"`.
- Exam switcher hides `gk` while nav links to it.
- Notes highlights and selected exam are device-local only.
- Current affairs ingest is not wired to Compose/cron.
- Ingest `why_exam_relevant` is a static template.
- Frontend logout vs API logout mismatch.

---

## Bugs / questionable behavior

- **Refreshing a test resets the timer and clears answers** (state is client-only).
- **Multiple submissions** of the same `test_id` create multiple attempts.
- Analytics snapshot `overall_accuracy_pct` is the **last attempt’s** accuracy, not a rolling overall (overview computes overall from attempts separately).
- Progress “cleared” = ever answered correctly once — easy to misread as mastery.
- XP includes **all** attempts including target sets (`xp.py` does not filter `test_kind`), while subject progress **excludes** target sets — inconsistent.
- Unseen-question selection in `modules/tests` counts **all** attempt answers including target sets; `create-topic` legacy path excludes `target_set`. Two code paths differ.
- Mock tests pick a random mix, not a balanced subject quota (despite UPSC being multi-subject).
- No negative marking.
- `accuracy_pct` stored as int on `TestAttempt` (submit computes float then `int(accuracy)`).
- Avatar data URLs up to ~350k characters in Postgres.
- `schema_compat` + `create_all` can hide missing migrations in prod if misconfigured.

---

## Performance

- Subject/topic progress loads all matching answer rows into memory.
- Unseen sampling uses `NOT IN` subquery on all past question ids.
- No query cache; Redis unused for reads.
- Fine for a local MVP; not characterized with metrics (do not claim “fast at scale”).

---

## Tests

- Backend: `test_health` only.
- Frontend: trivial Vitest example.
- No tests for scoring, entitlements, billing, OTP, CA ingest.

---

## Deployment

- No production host, CI, or frontend Docker image.
- Compose nginx does not serve the SPA.
- `AUTO_CREATE_TABLES` used in Compose (`=1`).
- Razorpay not evidenced as live.

---

## Technical debt

- Duplicate test routers (`app/tests` vs `app/modules/tests`).
- Duplicate exam routers (modular vs legacy).
- Unused `structlog`; possibly unused `faker` at runtime.
- `lovable-tagger` in frontend devDependencies (scaffold origin).
- Mixed naming Practica vs UPSC Practice AI.
- JSON `question_ids` vs relational purity.
- Billing `subscriptions.plan` vs entitlements table — two sources of “what they paid”.

---

## Dependencies vs usage

Do not say “we use Redis for caching” or “we use structlog for observability” or “we use Next.js.”
