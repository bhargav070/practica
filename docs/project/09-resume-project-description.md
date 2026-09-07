# Resume Project Description

**Honesty rules:** No user counts, no latency/scale claims, no production URL, no LLM features, no “I wrote every line.” Strongest **actual** engineering: FastAPI domain APIs, JWT with refresh rotation, entitlement gating, Postgres attempt/scoring model, billing checkout state machine, RSS metadata ingest, bilingual question pipeline.

Suggested **project title:** Practica — Multi-exam MCQ Practice Platform  

Suggested **stack line:** FastAPI, PostgreSQL, SQLAlchemy, JWT, Redis, Razorpay (optional), React, TypeScript, Vite

---

## Version 1 — Current MVP (use this now)

- Built a FastAPI + PostgreSQL exam-prep backend with JWT access/refresh auth (rotating refresh tokens), email OTP (Redis TTL store), and catalogue entitlements (free peek vs paid exam vs premium-all, with a shared GK catalogue unlocked for all signed-in users).
- Implemented timed MCQ practice: server-side test generation (unseen-question preference), submission scoring, per-question attempt rows, weak-topic flags, IST streaks, and analytics derived from attempt history rather than a single stored “progress” column.
- Added chapter notes as structured JSON, bilingual question fields, mock papers from exam-specific timing templates, and a current-affairs feed that stores source metadata and outbound URLs (RSS ingest worker; no article-body scraping).
- Integrated a checkout flow with mock payments in development and Razorpay order/verify/webhook hooks when keys are configured; gated mocks and mission sets using HTTP 402 entitlement checks.

**Do not add:** deployed on AWS, 10k users, AI tutor, real-time generation, Kafka, microservices, Kubernetes.

---

## Version 2 — After Deployment (only after it is actually hosted)

Use Version 1, then you may add **one** factual hosting bullet, for example:

- Deployed the API and SPA behind HTTPS with production `JWT_SECRET_KEY`, disabled demo-account bootstrap, and configured Razorpay webhooks with signature verification.

Still do **not** invent traffic or uptime percentages unless you measure them.

---

## Version 3 — After the next major milestone (realistic)

Pick **one** milestone you actually ship (examples: idempotent test submit + persisted in-progress attempts; user-saved CA articles + read state; authenticated admin + Alembic-only schema in prod; automated API tests for scoring/entitlements). Then:

- Hardened the practice engine with (state what you built: e.g. server-side in-progress answers, single-submit constraint, negative marking per exam pattern).
- Added user-scoped current-affairs saves/read tracking on top of the existing URL-metadata feed, without scraping full articles.
- Increased backend test coverage for scoring, entitlements, and checkout fulfillment (cite approximate test count only if true).

Still no fake AI unless an LLM job with review actually ships.

---

## ATS keywords (only if you can discuss them)

FastAPI, REST APIs, PostgreSQL, SQLAlchemy, Alembic, JWT, OAuth 2.0, Redis, RBAC/entitlements (say “entitlement-based access”, not full RBAC), payment webhooks, idempotency (only after you add it), RSS ingest, React, TypeScript.

Avoid: GraphQL, Kafka, Kubernetes, LangChain, OpenAI — unless added.

---

## Claims you must be able to defend

| Claim | What to say |
| ----- | ----------- |
| JWT + refresh rotation | `auth/service.py` `refresh()` revokes old row |
| Password hashing | passlib pbkdf2_sha256 / bcrypt verify |
| Scoring | Equality to `correct_option`; unanswered wrong; no negative marking |
| Progress % | Distinct correctly answered questions / bank size |
| Entitlements | `entitlements.py` index limits + `gk` full free |
| CA | Metadata + URL; keyword RSS filter; unique URL |
| Razorpay | Checkout session + verify/webhook; mock when no keys |
| Redis | OTP only, not cache |
| Frontend | Vite React, not Next.js |

If an interviewer asks “did you use AI to generate questions in the product?”: **No.** Hindi banks and quota-fill scripts remix/translate offline; the live API samples existing rows.
