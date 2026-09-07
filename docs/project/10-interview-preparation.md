# Interview Preparation

Defend the **running system**, not `docs/01-PRD.md` (that PRD still describes Next.js-era / AI-generation ambitions).

---

## A. Project explanation

### 30 seconds

Practica is a web app for competitive-exam MCQ practice. I built a FastAPI backend on PostgreSQL: students authenticate with JWT, generate timed tests from a question bank, submit answers, and see scores, explanations, and topic progress. There’s also a shared GK catalogue and a current-affairs page that lists exam-relevant article links, not scraped full text.

### 1 minute

Students sign up with email OTP or Google, then get a free peek at UPSC (limited subjects/chapters/mocks). GK is fully unlocked for every logged-in user so we don’t duplicate GK under every exam. Practice tests sample unseen questions when possible, store the paper as JSON question ids, and score on the server. Notes are JSON blocks per chapter. Current affairs come from seeded links plus an optional RSS worker that stores titles, short summaries, and URLs. Payments can go through Razorpay; locally we use a mock provider.

### 2 minutes

Architecture is a Vite React SPA talking to FastAPI `/api/v1`. Postgres holds users, catalogues (exam → subject → topic → questions/notes), generated tests, attempts, billing sessions, and CA metadata. Redis holds hashed OTPs with an in-memory fallback. Authorization is entitlement-based: rows in `user_exam_entitlements` or `premium_all_exams`, plus index-based free limits. Analytics and “progress %” are computed from `attempt_answers`, not a separate progress table — that’s why reseeding UPSC questions required fallbacks. I would not call this a microservice architecture or an AI platform. The main gaps I’d discuss: unauthenticated admin question APIs, tokens in localStorage, no idempotent submit, almost no automated tests, and no production deploy yet.

---

## B. Architecture questions (15+)

1. **Walk through the high-level architecture.**  
   *Tests:* communication skill.  
   *Understand:* SPA vs API vs Postgres vs Redis vs optional Razorpay/RSS.  
   *Answer:* Diagram in `02-current-architecture.md`. Nginx in Compose does not serve the SPA.  
   *Files:* `main.py`, `docker-compose.yml`, `frontend/src/App.tsx`

2. **Why a monolith FastAPI app instead of microservices?**  
   *Tests:* judgment.  
   *Answer:* One team, one product, shared transactions for submit+streak+snapshot. Splitting would add ops without traffic.  
   *Files:* `backend/app/`

3. **How does the frontend talk to the API?**  
   Axios + Bearer; 401 refresh retry.  
   *Files:* `frontend/src/lib/api.ts`

4. **Where is session state?**  
   JWT stateless access; refresh rows in DB; SPA localStorage.  
   *Files:* `security.py`, `auth/service.py`, `auth-context.tsx`

5. **How are exams modeled?**  
   Normalised exams/subjects/topics; GK is another exam code, hidden from the switcher.  
   *Files:* `shared/models.py`, `modules/exams/router.py`

6. **Why store `question_ids` JSON on `tests` instead of a join table?**  
   Preserves paper order and snapshot of *which* questions were served; join table would also work and is easier to query. Trade-off: weaker relational integrity.  
   *Files:* `Test` model, `modules/tests/service.py`

7. **What happens if the question bank is reseeded?**  
   Submit can 400 if UUIDs gone; analytics falls back to snapshots/attempt aggregates.  
   *Files:* `tests/service.py`, `analytics/router.py`

8. **How is Redis used?**  
   OTP only. Not a cache. Fallback to memory (multi-process unsafe).  
   *Files:* `email_otp.py`

9. **How would you scale reads?**  
   Honest: no cache layer today. Later: cache exam catalogue; don’t cache personalized progress without TTL.  
   *Files:* `config.py` `redis_url` unused for cache

10. **Payments?**  
    CheckoutSession state machine; mock vs Razorpay; webhook signature.  
    *Files:* `billing/`

11. **Why 402 for entitlements?**  
    Distinguishes “paywall” from 403 forbidden/authz. Debatable REST; consistent in this API.  
    *Files:* `entitlements.py`

12. **Duplicate routers (`/tests` twice)?**  
    FastAPI merges routes on the same prefix. Create lives in `modules/tests`; submit in `app/tests`. Legacy `create-topic` still registered.  
    *Files:* `main.py`

13. **Is nginx part of production?**  
    Only local Compose; it proxies to backend, including `/`.  
    *Files:* `nginx/default.conf`

14. **Background jobs?**  
    No broker. CA ingest is a CLI module you’d cron.  
    *Files:* `workers/current_affairs_ingest.py`

15. **How do you keep the SPA and API CORS-safe?**  
    Allowlist + localhost regex; credentials true.  
    *Files:* `config.py`, `main.py`

16. **What’s wrong with `/admin/questions`?**  
    No auth — content injection risk.  
    *Files:* `admin/router.py`

---

## C. Backend topics (only if relevant)

**API design:** Resource-ish REST under `/api/v1`; some verbs (`create-mock`). Version prefix exists; no v2.

**Authentication:** See `05-authentication-and-authorization.md`.

**Database design:** 3NF-ish catalogue; JSON for papers, notes, tags, plan config. UUIDs. Unique constraints on emails, URLs, entitlement pairs.

**Error handling:** HTTPException + OperationalError → 503. Not a global problem-details standard.

**Validation:** Pydantic request models (email, password length, SKU regex).

**Transactions:** Typical `commit` after write; submit does multiple inserts then one commit (not an explicit `begin()` / savepoint). No distributed transactions.

**Query optimization:** Progress endpoints load answers into Python sets — fine for MVP, not for huge history. Unseen questions use `NOT IN` subquery. Composite index on questions.

**Concurrency:** Two submits of the same test can both insert attempts. Checkout fulfillment should be discussed from `billing/fulfillment.py` (idempotency by payment id — inspect before claiming).

**Caching:** None in app code except HTTP `no-store` on APIs.

**Background jobs:** Cron ingest only.

**External APIs:** RSS, Razorpay, Google, Resend/SMTP.

**Testing:** `GET /health` only. Frontend `expect(true).toBe(true)`.

**Deployment:** Local Docker for API/data; Vite separately. Not production.

---

## D. Feature-specific

**Exams loaded:** `GET /exams` + localStorage code.

**Tests:** `POST /tests/create` samples; `GET /tests/id/{id}` for runner.

**Submit:** Server compares options; writes attempts; streak IST.

**Progress:** Distinct correct / bank size; GK uses `exam_code=gk`.

**CA:** Auth GET feed; worker RSS; unique URL; featured flag.

**Extend:** New exam = seed catalogue + questions + optional timing in `exam_patterns.py`. CA save = new join table (not present).

---

## E. “Why did you choose this?”

Give **code-evident** reasons; don’t invent a committee decision.

| Choice | Problem | Alternatives | Trade-off |
| ------ | ------- | ------------ | --------- |
| FastAPI | Typed Python APIs | Django/Express | Fast to iterate; you own more structure |
| Postgres | Relational syllabus + attempts | Mongo | Strong constraints; JSON where lists needed |
| JWT in header | SPA on another origin | Cookies | XSS token theft vs simpler CORS |
| Vite React | Interactive runner | Next.js (README leftover) | CSR SPA; no SSR in repo |
| Redis OTP | Multi-instance TTL | DB OTPs | Memory fallback breaks multi-worker |
| Metadata-only CA | Copyright/cost | Full scrape | Students leave the site to read |
| Entitlement rows | Paid catalogues | One `plan` enum | Multiple single-exam purchases |
| pbkdf2 default | bcrypt backend issues (comment in code) | bcrypt-only | Slightly less common than bcrypt |

If you don’t remember why JSON `question_ids` vs association table, say so: “I inherited/kept this snapshot style; a join table would be cleaner for analytics.”

---

## F. What would you improve? (interview-strong)

Priority order:

1. Authenticate or remove `/admin`.  
2. Automated tests for submit scoring, entitlements, checkout.  
3. Idempotent submit + persist in-progress answers/timer.  
4. Revoke refresh on SPA logout; tighten JWT storage/TTL.  
5. Production secrets, no demo user, Alembic in prod (not `create_all`).  
6. Then CA save/read.  
7. Then maybe LLM **with review** — not first.

Avoid “I’d rewrite it in Kubernetes + Kafka” unless asked about hypothetical scale.
