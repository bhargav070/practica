# Feature Documentation

Each feature: user flow, frontend, backend, database, files, limitations, possible improvements.

---

## Authentication

### User flow

1. Sign up: account form → OTP → choose Free or paid SKU → (if paid) checkout → land in `/app`.
2. Log in: email/password or Google.
3. Session persists in `localStorage` until tokens fail or user clicks logout (local clear only).

### Frontend

- `pages/Signup.tsx`, `pages/Login.tsx`, `pages/LoginGoogleCallback.tsx`
- `context/auth-context.tsx`, `lib/api.ts`, `components/practica/ProtectedRoute.tsx`

### Backend / DB

OTP Redis/memory; users + refresh_tokens; optional Google fields. See `05-authentication-and-authorization.md`.

### Limitations

- Logout does not revoke refresh.
- Tokens in localStorage.
- Console email returns OTP in API JSON.
- Demo password in config for non-production.

### Improvements

HttpOnly cookies, rate limits, call `/auth/logout`, shorter access TTL, disable `debug_otp` entirely outside local.

---

## Exams

### What the exams page does

`/app/exams` lists live vs preview catalogues from `GET /exams`. Selecting an unlocked exam writes `practica_selected_exam_code` and navigates to `/app/subjects`. Locked exams toast and send the user to `/pricing`.

GK is **not** listed (`_HIDDEN_EXAM_CODES`). Students open GK via nav `/app/gk`.

### How exams are retrieved

`modules/exams/service.ensure_exam_catalogue` then `list_exams`. Access level computed per user (or `locked` if anonymous).

### Exam selection

Client-only localStorage. APIs take `exam_code` query params; they do not read the SPA cookie/store.

### Storage

`exams` table; seeded by `scripts/seed.py`, `seed_ssc_cgl.py`, `scripts/seed_gk.py`.

### Files

- FE: `pages/app/Exams.tsx`, `hooks/useSelectedExam.ts`
- BE: `modules/exams/router.py`, `service.py`

### Limitations

- Hidden/live flags are product choices in code, not a CMS.
- Selected exam can disagree with URL if user bookmarks GK vs subjects.

### Improvements

Server-side last-selected exam; don’t hide GK if you want one switcher.

---

## Tests (practice, mocks, missions)

### How tests are loaded

1. Create: `POST /tests/create` or `/tests/create-mock` or target-practice start.
2. Navigate to `/app/practice/:testId`.
3. `GET /tests/id/:id` loads the same `question_ids` (needed after refresh).

Questions in the runner omit `correct_option` / explanations (`question_public_dict`).

### Question representation

Four options A–D, bilingual fields, tags, `source_type`, derived PYQ flags (`question_payload.py`).

### Answer submission

Client builds `{ question_id, selected_option, time_spent_sec }` and `POST /tests/{id}/submit`. Scoring is server-side equality to `correct_option`.

`score` = number correct. `accuracy_pct` = correct / number of question ids on the test. Unanswered count as incorrect.

Weak topics: per-topic accuracy &lt; 60% on that attempt (practice/mock only).

### Results

Navigate to `/app/results/:attemptId`. Reload uses `GET /tests/attempts/:id`.

### Progress storage

Not a running “in-test” row. After submit: `test_attempts` + `attempt_answers` + snapshot + streak.

### Refresh / leave

- **Refresh:** paper reloads from DB; **timer resets** (`useEffect` on `time_limit_sec`); **answers lost**.
- **In-app navigation / tab close:** `useLeaveTestGuard` warns; abandon does **not** auto-submit.
- Timer expiry auto-submits (`Practice.tsx`).

### Files

- FE: `Practice.tsx`, `Results.tsx`, `Topics.tsx`, `MockTests.tsx`, `useLeaveTestGuard.ts`
- BE: `modules/tests/service.py`, `tests/service.py` (submit), `exam_patterns.py`

### Limitations

- Multiple submits of the same `test_id` allowed (duplicate attempts).
- No negative marking (UPSC Prelims has it; this MVP does not).
- Mocks are random samples, not a fixed published paper.
- Unseen-question query can be heavy (`NOT IN` subquery).
- `GET /tests/mocks` is public.

### Improvements

Idempotent submit (`UNIQUE(test_id)` or status on `tests`); persist answers/timer server-side; negative marking flag per exam; auth on mock list.

---

## Notes

### Retrieval / display

Notes hub `GET /notes?exam_code=`. Chapter page `GET /subjects/{id}/notes` then `GET /topics/{id}/notes`. `NoteRenderer` renders `content_blocks`.

### Association

Exactly one `topic_notes` row per `topics.id`. Notes follow exam → subject → topic.

### Highlights

`localStorage` key `practica.notes.highlights.{topicId}`. Not synced to the server.

### Auth

Any logged-in user; not gated by paid plan.

### Files

- FE: `Notes.tsx`, `NotesHub.tsx`, `NoteRenderer.tsx`
- BE: `modules/notes/router.py`
- Seed: exam-specific notes under `backend/scripts/data/exams/`

### Limitations

- JSON in Postgres (CDN plan exists but unused).
- Highlights vanish on another device.
- Large notes increase DB payload.

### Improvements

CDN/object storage; server-side highlights; search.

---

## GK progress

### What progress means

Same as other catalogues:

- **Subject/topic `progress_pct`:** count of distinct questions the user has answered **correctly at least once**, divided by active question count.
- **`attempted_count`:** distinct questions answered (right or wrong).
- **`avg_accuracy_pct`:** correctness over all answer rows (repeats count).
- **GK page overall %:** weighted by `question_count` across GK subjects (`GkJourney.tsx`).

Mission/target attempts are excluded from these aggregations.

### How questions associate with GK

Seed creates `exams.code = gk` with subjects like Rajasthan GK, India GK, World GK, Static Misc GK. Questions are normal `questions` rows under those topics.

### Calculation / storage

**Not stored.** Computed on `GET /subjects` and `GET /subjects/{id}/topics`.

Creating a GK set: `POST /tests/create` with 10 questions from a topic (`GkJourney`).

### Files

- FE: `GkJourney.tsx`
- BE: `modules/subjects/router.py`, `modules/topics/router.py`, `scripts/seed_gk.py`
- Entitlements: full access for `gk` even on free tier

### Limitations

- Clearing progress requires answering correctly once, not “mastery over time”.
- GK content completeness depends on seed batches (`gk_current_affair_build_plan.md` still marks question authoring in progress).
- Progress includes only practice/mock, not informal reading.

### Improvements

Spaced repetition; per-question last-seen; separate “coverage” vs “accuracy” in the UI copy so “path clear” is not confused with mastery.

---

## Current affairs

### Where articles come from

1. **Seed** curated rows (`seed_current_affairs` / GK seed) including featured editorials.
2. **RSS ingest worker** (optional cron): PIB, PRS, Down To Earth, UN News, WHO, IMF, ISRO.

Bodies are **never** stored. Students click `url` and read on the source site.

### Fetch (student)

`GET /current-affairs` after login. SPA `CurrentAffairs.tsx` filters by category client-driven query param.

### Filter / “important”

- Category/region query on items.
- Sort: featured first, then `published_on` desc, then `created_at`.
- Featured rail: `is_featured=true` (seeded editorial picks; ingest sets `is_featured=false`).
- Keyword keep/drop only at **ingest** time (`RELEVANT` / `NOISE` regex). The API does not re-rank by importance.

### Display

Masthead, reading guide, featured card, category chips, source library, disclaimer that this is not a full newspaper.

### Stored data

`current_affairs_items`, `current_affairs_sources` only.

### Limitations

- Keyword filter is crude (misses relevant titles; keeps weak matches).
- `why_exam_relevant` on ingest is a **fixed template**, not article-specific.
- No read tracking, bookmarks, or quizzes.
- Auth required to see public RSS-derived links.
- Worker is not scheduled in Compose (manual/cron).
- Duplicate URLs skipped; same story on different URLs can duplicate.
- RSS `summary` is truncated metadata, not a study note.

### Improvements

See `08-current-affairs-future-roadmap.md`. First: persist ingest in ops, then user save/read — **not** LLM quizzes.

---

## Other implemented features (brief)

### Dashboard / analytics

`Dashboard.tsx` calls `/analytics/overview` and `/analytics/progress`. XP/stars derived in `users/xp.py` (not a stored XP column).

### Profile

`PATCH /me` education/experience JSON; avatar as data URL (can bloat DB).

### Billing / pricing

`Pricing.tsx`, `Signup.tsx` checkout. Mock vs Razorpay from `/billing/provider`.

### Target practice

Plan JSON of sets; start set creates a test; accuracy threshold unlocks next set (`target_practice/service.py`).

### Content protection

`ContentProtection.tsx` + API cache headers. Cannot stop screenshots.
