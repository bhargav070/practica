# Practica — Project Overview

**Last inspected:** 6 September 2026  
**Milestone:** Local MVP (multi-exam practice + shared GK hub + current-affairs discovery). Not production-deployed.

## What Practica is

Practica is a web exam-preparation product for Indian competitive exams. Students sign in, pick a catalogue (for example UPSC or SSC CGL), practice timed MCQs, read chapter notes, track accuracy/progress, and use a shared General Knowledge hub plus a current-affairs reading desk.

The in-repo product name is **Practica**. Older files still say **UPSC Practice AI**. That older name is leftover planning branding. The running API title is still `UPSC Practice AI API` in `backend/app/core/config.py`.

## Problem it solves

Aspirants need structured MCQ practice with explanations, syllabus-shaped notes, and a way to keep up with exam-relevant news. Practica’s current product is **practice-first**: generate a set, attempt it under a timer, submit, review answers, and see progress by subject/topic.

It does **not** currently generate questions with an LLM at request time, and it does **not** scrape or store full news article bodies.

## Intended users

- Students preparing for UPSC CSE Prelims-style MCQs (`exam.code = upsc`).
- Students preparing for SSC CGL (`exam.code = ssc_cgl`).
- Any logged-in student using the shared GK catalogue (`exam.code = gk`) and Current Affairs desk.

There is no separate student/admin UI for content ops. An unauthenticated `/admin` question-import API exists (see limitations).

## Current MVP (what a student can actually do)

After email/password login (or Google OAuth if keys are configured):

1. Open `/app` (protected). See dashboard analytics, streak, XP.
2. Choose an exam on `/app/exams` (GK is hidden from this switcher).
3. Browse subjects and chapters, start a practice set, sit a timed test, submit, review results.
4. Sit mock tests from a code-defined mock catalogue.
5. Create a “mission” / target-practice plan (paid catalogues for starting sets).
6. Read chapter notes (JSON content blocks). Highlights are saved in the browser only.
7. Use `/app/gk` to browse the shared GK syllabus and start GK practice.
8. Use `/app/current-affairs` to browse featured/recent article **links** and a trusted-sources library.
9. Optionally buy a single catalogue (₹500) or all catalogues (₹1500) via Razorpay or a mock checkout in development.

## Broader product vision

Help students prepare for competitive exams through structured practice, notes, current affairs, and progress tracking. Longer-term ideas (not implemented unless listed below) include saving articles, generating quizzes from news, LLM-authored hard questions, and a personalized CA question bank.

Planning documents in `docs/01-PRD.md` and `docs/UPSC-Practice-AI-Master-Blueprint.md` describe a larger “Duolingo + Testbook + AI tutor” vision. Treat those as **product intent**, not a description of the running system.

## Status of features

| Area | Status | Notes |
| ---- | ------ | ----- |
| Email/password auth + JWT | **Implemented** | OTP signup, refresh rotation, localStorage tokens |
| Google OAuth | **Partially implemented** | Code exists; requires `GOOGLE_OAUTH_*` env |
| Exam catalogues (UPSC, SSC CGL) | **Implemented** | Seeded content; `gk` is a third catalogue |
| Topic practice + timer + submit/review | **Implemented** | Answers live in React state until submit |
| Mocks | **Implemented** | Templates in code, questions sampled from DB |
| Notes | **Implemented** | DB-backed JSON blocks; device-local highlights |
| GK journey + GK progress | **Implemented** | Same subject/topic progress APIs with `exam_code=gk` |
| Current-affairs discovery | **Implemented** | Metadata + URLs; RSS ingest worker exists |
| CA save / read-tracking / CA quizzes / LLM | **Not started** | No user–article tables; no LLM in app runtime |
| Billing (Razorpay + mock) | **Implemented** (dev-ready) | Production keys/webhooks not evidenced as live |
| Analytics, streaks, XP | **Implemented** | Snapshot + live answer aggregation |
| Target practice / missions | **Implemented** | Gated for unpaid users on set start |
| Hindi bilingual questions | **Implemented** | Fields on questions; generation scripts exist |
| Production deployment | **Not started** | Docker Compose is local; frontend is Vite locally |
| Automated tests | **Not started** (effectively) | One health test; frontend example test |
| Admin content API | **Partially implemented** | Create/import/patch questions **without auth** |

## Implemented vs planned vs out of scope

### Implemented

- Auth, entitlements (free peek / paid exam / premium all / GK full-free).
- Practice, mocks, notes, dashboard, profile.
- Shared GK hub and CA feed (links only).
- Seed pipelines for UPSC, SSC CGL, GK.
- Optional daily RSS ingest for CA metadata.

### Planned (documented, not built as product features)

- Save articles, read receipts, notes/summaries from articles, LLM quizzes, personalized CA bank.
- Notes CDN (R2) — `docs/06-Notes-CDN-Plan.md` is a plan, not the current serving path.
- Production Razorpay go-live checklist in `docs/05-Payment-Gateway.md`.

### Explicitly out of scope for now (not in the running app)

- Native mobile apps.
- UPSC Mains answer writing / handwriting upload.
- Real-time AI generation of questions per request.
- Scraping and storing full news HTML.
- Claiming production traffic, latency SLOs, or live user metrics.

## Naming inconsistency (important for future chats)

| Source | What it says |
| ------ | ------------ |
| UI, JWT localStorage keys, SMTP from-address | Practica |
| Root `README.md` | Next.js 15 frontend — **incorrect**; frontend is Vite + React |
| `docs/01-PRD.md` | UPSC Practice AI Phase 1 |
| FastAPI `app_name` | UPSC Practice AI API |

When explaining the project, use **Practica** and describe the stack from this folder, not from the root README.
