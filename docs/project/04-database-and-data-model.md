# Database and Data Model

**Technology:** PostgreSQL.  
**ORM:** SQLAlchemy mapped classes in `backend/app/shared/models.py`.  
**Migrations:** Alembic under `backend/alembic/versions/`. Dev also uses `schema_compat.py` + optional `create_all`.

UUIDs (`uuid.uuid4`) are primary keys unless noted.

## Entity relationship (actual)

```
User 1──* RefreshToken
User 1──* UserExamEntitlement *──1 Exam
User 1──* Test 1──* TestAttempt 1──* AttemptAnswer *──1 Question
User 1──* AnalyticsSnapshot
User 1──* Subscription
User 1──* Payment
User 1──* CheckoutSession (nullable user_id for signup checkouts)
User 1──* TargetPracticePlan *──1 Exam

Exam 1──* Subject 1──* Topic 1──1 TopicNote
Subject 1──* Question
Topic   1──* Question

CurrentAffairsItem     (standalone, unique url)
CurrentAffairsSource   (standalone, unique url)
AdminUser              (standalone; unused by routers)
```

There is **no** table linking users to current-affairs items (no saves, no read receipts).

## Tables

### `users`

| Field | Notes |
| ----- | ----- |
| `id` PK UUID | JWT `sub` |
| `email` unique indexed | Login identity |
| `full_name` | |
| `password_hash` nullable | Null for Google-only accounts |
| `oauth_provider`, `oauth_subject` | Google linkage |
| `premium_all_exams` | SKU exam_all |
| `streak_count`, `streak_last_date` | IST day streak |
| `is_active` | Auth rejects inactive |
| `avatar_url`, `bio`, `headline` | Profile |
| `education`, `experience` | JSON lists |
| `created_at`, `updated_at` | |

### `refresh_tokens`

| Field | Notes |
| ----- | ----- |
| `user_id` FK users CASCADE | |
| `token` unique Text | Raw refresh JWT stored |
| `is_revoked` | Rotation sets true |
| `expires_at` | Indexed |

### `user_exam_entitlements`

Unique `(user_id, exam_id)`. Paid single-catalogue access. Free-tier peek does **not** insert rows. Shared GK access also does **not** require a row (`SHARED_FREE_FULL_ACCESS_CODES = {gk}`).

### `exams`

| Field | Notes |
| ----- | ----- |
| `code` unique | `upsc`, `ssc_cgl`, `gk`, … |
| `name`, `description`, `is_live` | Listing; GK hidden in `/exams` API |

### `subjects`

FK `exam_id`. Unique `(exam_id, name)`. `order` for display. Free tier unlocks first 2 subjects by this order.

### `topics`

FK `subject_id`. Unique `(subject_id, name)`. `order` for display. Free tier unlocks first 3 chapters.

### `topic_notes`

One note per topic (`topic_id` unique). `content_blocks` JSON (headings, paragraphs, diagrams, timelines). `reading_time_min`.

### `questions`

| Field | Notes |
| ----- | ----- |
| `subject_id`, `topic_id` FKs | Indexed together with `is_active` |
| `difficulty` enum | easy/medium/hard |
| `question_text`, `option_a`–`d` | English |
| `*_hi`, `explanation_hi` | Hindi |
| `correct_option` enum A–D | Used only at submit/review |
| `explanation` | Shown after submit |
| `tags` JSON | PYQ year tags etc. |
| `source_type` | e.g. seed |
| `is_active` | Sampling filter |

Composite index: `ix_questions_subject_topic_active`.

### `tests`

Generated paper for one user.

| Field | Notes |
| ----- | ----- |
| `user_id`, `subject_id` | Mock uses an “anchor” subject |
| `topic_id` nullable | Single-topic practice |
| `topic_ids` JSON | Multi-topic |
| `question_ids` JSON list of UUID strings | Order of the paper |
| `time_limit_sec` | From exam timing helpers |
| `test_kind` | `practice`, `mock`, `target_set` |
| `mock_template_id` | Code-defined mock id |

No unique constraint preventing multiple submissions of the same `tests.id`.

### `test_attempts`

Score aggregates: `score` (equals correct_count), `correct_count`, `incorrect_count`, `accuracy_pct` (int on the row; API may return float on submit).

### `attempt_answers`

Per question: `selected_option`, `is_correct`, `time_spent_sec`.

### `analytics_snapshots`

Written after non-target submits. `overall_accuracy_pct` is **that attempt’s** accuracy, not a true rolling overall. Weak topics JSON. Analytics overview prefers live `attempt_answers` and falls back to snapshots.

### Billing

- `subscriptions` — last plan slug + status.
- `checkout_sessions` — signup or purchase; may store `password_hash` for unpaid signup checkout; Razorpay order ids; status machine.
- `payments` — captured amounts in paise; `provider` `razorpay` or `mock`.

### `target_practice_plans`

Per user+exam mission: `days_left`, `pace`, `sets_config` JSON, `current_set_index`, `status`.

### Current affairs

**`current_affairs_items`**

- Unique `url`.
- `title`, `summary`, `why_exam_relevant` (ingest uses a fixed template string).
- `source_name`, `category`, `region`.
- `published_on`, `is_featured`, `is_active`.
- Ingest archives non-featured rows older than ~120 days (`is_active=false`).

**`current_affairs_sources`**

- Trusted library (name, url, blurb, category, sort_order).

### `admin_users`

Email + password_hash. **No router uses this table.**

## How product concepts map to data

| Product concept | Representation |
| --------------- | -------------- |
| User account | `users` |
| Session | JWT + `refresh_tokens` |
| Exam catalogue | `exams` |
| Syllabus | `subjects` / `topics` |
| MCQ bank | `questions` |
| A sitting | `tests` then `test_attempts` |
| GK | Same hierarchy with `exams.code = gk` |
| GK progress | Computed from `attempt_answers` joined to `questions` for that exam’s subjects — **not** a separate progress table |
| Notes | `topic_notes` |
| CA articles | `current_affairs_items` (link + metadata) |
| Paid access | `user_exam_entitlements` and/or `users.premium_all_exams` |

## Indexes and constraints (implemented)

- Unique emails, exam codes, subject names per exam, topic names per subject, CA URLs.
- Unique user+exam entitlement.
- FKs as listed; some question FKs omit `ondelete` (unlike notes/entitlements).
- Question sampling index on `(subject_id, topic_id, is_active)`.

## What is not in the database

- In-progress test answers (client-only until submit).
- Note highlights (browser `localStorage`).
- Selected exam (browser `localStorage`).
- User saved articles / read flags / CA-generated questions.
- LLM job logs or token usage.

## Operational notes

- `scripts/seed.py` can wipe **UPSC** questions (and related attempt answers) then reseed — this is why analytics has fallbacks when question UUIDs disappear.
- Compose DB name remains `upsc_practice_ai` from an earlier product name.
