# API Documentation

Base path: `/api/v1` except health.  
Auth: `Authorization: Bearer <access_token>` unless stated.

Do not treat `docs/03-API-Spec.md` as the live contract; this file matches routers in `backend/app/`.

Typical errors: `400` validation/business, `401` auth, `402` entitlement, `404` missing, `409` email exists, `503` DB/email.

---

## Health

| Method | Route | Auth | Purpose |
| ------ | ----- | ---- | ------- |
| GET | `/health` | No | `{ "status": "ok" }` |
| GET | `/health/db` | No | SELECT 1; 503 if Postgres down |

Files: `backend/app/main.py`.

---

## Authentication

### POST `/auth/otp/send`

- **Auth:** No.
- **Body:** `{ "email": str, "purpose": "signup" }`
- **DB:** Read `users` for duplicate email.
- **Redis:** `otp:signup:<email>` hashed OTP.
- **200:** `{ ok, message, expires_in_seconds, debug_otp? }` (`debug_otp` only if `EMAIL_PROVIDER=console`).
- **409:** already registered. **503:** email send failed.
- **Files:** `auth/router.py`, `auth/email_otp.py`

### POST `/auth/otp/verify`

- **Body:** `{ email, otp, purpose }`
- **200:** `{ email_verification_token, email }`
- **400:** invalid/expired OTP.

### POST `/auth/signup`

- **Body:** `{ email, full_name, password, email_verification_token }`
- **DB:** insert `users`, `refresh_tokens`.
- **200:** `{ access_token, refresh_token, token_type }`.
- **409:** email exists. **400:** bad verify token.

### POST `/auth/signup-paid`

- Legacy mock card/UPI. **400** if production or Razorpay provider.
- **Files:** `auth/service.py` `signup_with_payment`

### POST `/auth/login`

- **Body:** `{ email, password }`
- **401:** invalid credentials.

### POST `/auth/refresh`

- **Body:** `{ refresh_token }`
- Rotates refresh row.

### POST `/auth/logout`

- **Body:** `{ refresh_token }`
- **200:** `{ success: true }` even if token unknown.

### GET `/auth/google/url`

- **Query:** `redirect_uri`
- **200:** `{ url }`

### POST `/auth/google/exchange`

- **Body:** `{ code, redirect_uri }`
- **200:** token pair.

---

## Users

### GET `/me`

- **Auth:** Yes.
- Profile + `tier`, entitlements, XP fields from `users/xp.py`.
- **Files:** `users/router.py`

### PATCH `/me`

- **Body:** optional `full_name`, `headline`, `bio`, `avatar_url` (data URL or http(s), max ~350k chars), `education[]`, `experience[]`.

---

## Exams

### GET `/exams`

- **Auth:** Optional.
- Ensures catalogue via `ensure_exam_catalogue`.
- Hides codes `upsc_cse_prelims` and `gk`.
- **Response item:** `id, code, name, description, is_live, access_level (full|free|locked), is_locked`.
- **Files:** `modules/exams/router.py`, `core/entitlements.py`

### Legacy (unauthenticated)

- GET `/legacy/exams`
- GET `/legacy/subjects`
- GET `/legacy/exams/{exam_id}/subjects`
- GET `/legacy/subjects/{subject_id}/topics`

**Files:** `app/exams/router.py`

---

## Subjects and topics (progress)

### GET `/subjects?exam_code=upsc`

- **Auth:** Yes.
- **402** if catalogue locked.
- **DB:** count questions/topics; join attempts excluding `target_set`.
- **progress_pct:** unique questions with at least one correct / total active questions in subject.
- **avg_accuracy_pct:** correct answers / all answers for that subject.
- **is_locked:** free-tier subject index ≥ 2 (unless full access).
- **Files:** `modules/subjects/router.py`

### GET `/subjects/{subject_id}/topics`

- **Auth:** Yes. **402** if subject locked.
- Same progress math per topic. Chapter lock: index ≥ 3 for free users.
- **difficulty** field is hard-coded `"medium"` in the router (not from DB mix).
- **Files:** `modules/topics/router.py`

---

## Tests

### GET `/tests/mocks?exam_code=upsc`

- **Auth:** No.
- Returns in-memory templates from `exam_patterns.mock_catalogue`.

### POST `/tests/create`

- **Auth:** Yes.
- **Body:** `{ subject_id, topic_ids?: string[], num_questions?: 1–100 default 30 }`
- Prefer unseen questions (`attempt_answers` for user), then refill random.
- Entitlement checks on exam/subject/chapter.
- **DB insert:** `tests`.
- **Response:** `{ test_id, time_limit_sec, test_kind, questions[] }` — **no correct answers**.
- **Files:** `modules/tests/router.py`, `modules/tests/service.py`

### POST `/tests/create-mock`

- **Body:** `{ exam_code, mock_id }`
- Samples across all subjects in exam; `test_kind=mock`.
- **402** if mock quota exceeded (free: 1).

### POST `/tests/create-topic` (legacy)

- **Body:** `{ subject_id, topic_id, question_count: 10|30|50 }`
- **Files:** `app/tests/router.py` + `tests/service.create_test`
- Frontend **does not** call this; SPA uses `/tests/create`.

### GET `/tests/id/{test_id}`

- **Auth:** Yes. Must own the test.
- Reloads questions in stored order. Correct answers still omitted.

### POST `/tests/{test_id}/submit`

- **Auth:** Yes. Owner only.
- **Body:** `{ answers: [{ question_id, selected_option?, time_spent_sec }] }`
- Compare to `correct_option`. Unanswered = incorrect.
- Insert `test_attempts`, `attempt_answers`, optional `analytics_snapshots`.
- Update streak; if `target_set`, unlock next mission set.
- **400** if question UUIDs gone (reseed).
- **Response:** scores, `weak_topics` (topic accuracy < 60%, top 8; empty for target), `detailed[]` with explanations.

### GET `/tests/history`

- Last 50 attempts excluding `test_kind=target_set`.

### GET `/tests/attempts/{attempt_id}`

- Review payload; `weak_topics` empty in rebuild path.

---

## Notes

All require auth. Notes are **not** plan-gated (`del user` after auth).

| Method | Route | Purpose |
| ------ | ----- | ------- |
| GET | `/notes?exam_code=` | Groups of topic summaries with notes |
| GET | `/subjects/{id}/notes` | Summaries for a subject |
| GET | `/topics/{id}/notes` | Full `content_blocks` |

**404** if no note row. **Files:** `modules/notes/router.py`

---

## GK progress

No dedicated GK API. Use:

- `GET /subjects?exam_code=gk`
- `GET /subjects/{id}/topics`
- `POST /tests/create` with GK subject/topic ids

Frontend: `pages/app/GkJourney.tsx`.

---

## Current affairs

### GET `/current-affairs`

- **Auth:** Yes (any logged-in user).
- **Query:** `category?`, `region?`, `limit` 1–100 default 40.
- **Response:** `{ items, featured, sources, categories }`
- **DB:** `current_affairs_items` (`is_active`), `current_affairs_sources`.
- Featured: `is_featured=true`, limit 8, independent of category filter.
- **Files:** `modules/current_affairs/router.py`, `service.py`

No POST/PATCH for saves or read state.

Ingest is **not** an HTTP API: `python -m app.workers.current_affairs_ingest`.

---

## Target practice

Prefix `/target-practice`. Auth required.

| Method | Route | Purpose |
| ------ | ----- | ------- |
| POST | `/plans` | `{ exam_code, days_left, pace }` create plan |
| GET | `/plans/active?exam_code=` | Active plan or null |
| GET | `/plans/{id}/analytics` | Plan stats |
| POST | `/plans/{id}/end` | End plan |
| POST | `/plans/{id}/sets/{set_index}/start` | Create `test_kind=target_set`; **402** if unpaid |

**Files:** `modules/target_practice/`

---

## Analytics

Auth required. Excludes target missions from aggregates.

| Method | Route | Purpose |
| ------ | ----- | ------- |
| GET | `/analytics/overview` | Accuracy, tests, streak, XP, weak topics |
| GET | `/analytics/weak-topics` | `{ items }` |
| GET | `/analytics/progress` | Per-exam coverage, sessions, accuracy trend |

**Files:** `analytics/router.py`

---

## Billing

| Method | Route | Auth | Purpose |
| ------ | ----- | ---- | ------- |
| GET | `/billing/plans` | No | SKU list |
| GET | `/billing/provider` | No | mock vs razorpay + key_id |
| GET | `/billing/subscription` | Yes | Current entitlement summary |
| POST | `/billing/checkout/create` | Optional; required for `purpose=purchase` | Create order |
| POST | `/billing/checkout/mock-confirm` | No (disabled in real production) | Simulate pay |
| POST | `/billing/checkout/verify` | No (proof is Razorpay signature) | Fulfill |
| POST | `/billing/webhooks/razorpay` | Signature header | Fulfill |
| POST | `/billing/purchase/mock` | Yes | Dev grant; 403 in production |

Checkout create body: `{ purpose: signup\|purchase, sku: exam_single\|exam_all, exam_code?, email?, full_name?, password?, email_verification_token? }`.

**Files:** `billing/router.py`, `service.py`, `fulfillment.py`

---

## Admin (no authentication)

| Method | Route | Purpose |
| ------ | ----- | ------- |
| POST | `/admin/questions/create` | Insert one question |
| POST | `/admin/questions/import` | Bulk insert |
| PATCH | `/admin/questions/{id}` | Update fields |

**Files:** `admin/router.py` — treat as a **security hole** until locked down.

---

## Endpoints the SPA does not use (still live)

- `/tests/create-topic`
- `/legacy/*`
- `/auth/signup-paid` (except mock/dev)
- `/auth/logout` (SPA does not call it)
- `/admin/*`
