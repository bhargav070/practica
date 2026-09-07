# Practica — Project Context (for future ChatGPT / Cursor chats)

Paste this file (or `docs/project/` as a whole) when starting a new conversation.

- **Last updated:** 6 September 2026  
- **Milestone:** Local MVP — practice engine + entitlements + GK hub + CA link feed  
- **Changed since previous update:** Initial `docs/project/` created from a full codebase inspection. Older `docs/01-PRD.md` / root README are **not** the source of truth.

---

## 1. Project name

**Practica** (UI, emails). Legacy name in some docs/config: **UPSC Practice AI**.

## 2. Product purpose

Help students prepare for Indian competitive exams via timed MCQ practice, chapter notes, progress/analytics, a shared GK journey, and a current-affairs **discovery** page (outbound links).

## 3. Current MVP status

**Implemented locally, not production-deployed.** Students can register/login, pick UPSC or SSC CGL (free limits apply), practice/mocks/notes, use full GK, browse CA links, optionally checkout (mock or Razorpay if keyed).

## 4. Current technology stack

- **Frontend:** Vite 5, React 18, TypeScript, React Router 6, TanStack Query, Axios, Tailwind/shadcn  
- **Backend:** FastAPI, SQLAlchemy, Pydantic Settings, Uvicorn  
- **DB:** PostgreSQL 16  
- **Auth:** JWT HS256 access + DB-backed rotating refresh; passlib pbkdf2_sha256/bcrypt; optional Google OAuth; Redis OTP  
- **Payments:** Razorpay SDK or mock  
- **Local infra:** Docker Compose (API, Postgres, Redis, nginx→API only)

**Not used in the running app:** Next.js, LLM APIs, Redis as cache, Celery, R2/CDN.

## 5. Current architecture

```
Browser SPA (:8080 Vite)
  → FastAPI :8000 /api/v1
       → PostgreSQL
       → Redis (OTP only)
       → optional Razorpay / Google / SMTP|Resend
       → optional RSS ingest worker (CLI)
```

Details: `02-current-architecture.md`.

## 6. Important database models

`backend/app/shared/models.py`: User, RefreshToken, UserExamEntitlement, Exam, Subject, Topic, TopicNote, Question, Test, TestAttempt, AttemptAnswer, AnalyticsSnapshot, Subscription, CheckoutSession, Payment, TargetPracticePlan, CurrentAffairsItem, CurrentAffairsSource, AdminUser (unused by routes).

GK = `exams.code = 'gk'`. CA has **no** user join tables.

## 7. Important APIs

Prefix `/api/v1`. Live list: `06-api-documentation.md`.

SPA uses: `/auth/*`, `/me`, `/exams`, `/subjects`, `/subjects/{id}/topics`, `/notes`, `/topics/{id}/notes`, `/tests/create`, `/tests/create-mock`, `/tests/mocks`, `/tests/id/{id}`, `/tests/{id}/submit`, `/tests/attempts/{id}`, `/current-affairs`, `/analytics/*`, `/billing/*`, `/target-practice/*`.

## 8. Implemented features

Auth (OTP signup, login, refresh), entitlements, practice/mocks/target plans, notes, dashboard analytics, XP/streaks, bilingual question fields, GK hub, CA feed + RSS worker, Razorpay/mock checkout.

## 9. Planned features (not built)

Save articles, read tracking, notes from articles, LLM quizzes, personalized CA bank, notes CDN, production deploy, real admin auth.

## 10. Current limitations

Unauthenticated admin writes; JWT in localStorage; logout doesn’t revoke refresh; refresh loses in-test answers/timer; duplicate submits; almost no tests; README stack is wrong; CA is links-only; no prod deploy. Full list: `12-known-issues-and-limitations.md`.

## 11. Important development decisions (evident in code)

- Shared GK catalogue instead of duplicating GK under every exam.  
- CA stores metadata+URL, not HTML.  
- Free peek by subject/chapter **index**, not a separate free-question table.  
- Test paper stored as JSON `question_ids`.  
- Scoring is exact option match; no negative marking.  
- Progress % = distinct questions ever correct / bank size.

## 12. Current roadmap (short)

1. Harden security + submit idempotency + tests.  
2. Deploy with real secrets.  
3. CA save/read.  
4. Only then LLM-with-review.  

See `11-development-roadmap.md`.

## 13. Important files

| Area | Path |
| ---- | ---- |
| API entry | `backend/app/main.py` |
| Models | `backend/app/shared/models.py` |
| Auth | `backend/app/auth/`, `core/security.py`, `core/deps.py` |
| Entitlements | `backend/app/core/entitlements.py` |
| Test generate | `backend/app/modules/tests/service.py` |
| Test submit | `backend/app/tests/service.py` |
| CA | `backend/app/modules/current_affairs/`, `workers/current_affairs_ingest.py` |
| SPA routes | `frontend/src/App.tsx` |
| HTTP client | `frontend/src/lib/api.ts` |
| Practice UI | `frontend/src/pages/app/Practice.tsx` |
| GK / CA UI | `GkJourney.tsx`, `CurrentAffairs.tsx` |

## 14. Resume-ready description

Use **Version 1** in `09-resume-project-description.md` only. No users/traffic/AI/deploy claims.

## 15. Interview preparation priorities

Be able to explain: JWT+refresh rotation, entitlement 402 rules, submit scoring, how progress is computed, why CA doesn’t store bodies, billing mock vs Razorpay, and the top security holes you would fix. Script: `10-interview-preparation.md`.

---

### Instructions for the assistant reading this

- Prefer this folder over `docs/01-PRD.md` and root `README.md` when they conflict.  
- Do not implement CA-LLM or scraping unless asked.  
- Distinguish implemented vs planned in every answer.
