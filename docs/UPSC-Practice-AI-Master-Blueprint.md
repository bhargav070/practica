# UPSC Practice AI
## Founder Blueprint and Technical Documentation

**Version:** 1.0  
**Date:** 29 April 2026  
**Prepared by:** Founding Team

---

## Document Control

| Field | Value |
|---|---|
| Product | UPSC Practice AI |
| Primary Scope | UPSC CSE Prelims Practice Engine |
| Document Type | Product + Technology + Business Master Blueprint |
| Intended Audience | Founders, Product, Engineering, Investors, Advisors |

---

## Table of Contents

1. Executive Summary  
2. Product Requirements (PRD)  
3. Technical Design and Architecture  
4. Database and Data Model  
5. Question Engine and AI Content Strategy  
6. API Specification  
7. Frontend Product Design  
8. Business Model and Financials  
9. Cost Estimation  
10. Go-To-Market (GTM) Plan  
11. Risks and Mitigation  
12. 90-Day Execution Plan  
13. 12-Month Scaling Roadmap  
14. Engineering Delivery Checklist  
15. Appendix

---

## 1. Executive Summary

UPSC Practice AI is a practice-first exam preparation SaaS platform focused on UPSC CSE Prelims in Phase 1.  
The product differentiates from lecture-heavy EdTech by delivering topic-wise intelligent practice, analytics-led weakness diagnosis, adaptive revision, and an AI-assisted content pipeline.

The strategy is to launch a high-retention, high-trust UPSC prelims engine first, then expand into additional exam categories and subjective answer evaluation.

---

## 2. Product Requirements (PRD)

### 2.1 Vision
Build the most effective practice-first platform for Indian competitive exam aspirants.

### 2.2 Why UPSC Prelims First
- Premium, serious and high-intent user base.
- Strong willingness to pay for measurable outcomes.
- MCQ-centric stage with clear scoring loops.
- Structured syllabus enables strong topic modeling.
- Architecture reusable for State PSC and other MCQ exams.

### 2.3 Phase 1 Scope (MVP)
- Web app only.
- UPSC CSE Prelims only.
- Subject/topic-based test generation.
- Test sizes: 10, 30, 50.
- Timer, submit, scoring, explanations, weak-topic tracking, accuracy.
- Daily streak.

### 2.4 Out of Scope (Phase 1)
- UPSC Mains answer writing.
- Multi-exam coverage.
- Native mobile apps.

### 2.5 Success Metrics
- Activation: first test within 24 hours.
- D7 and D30 retention.
- Weekly tests/user.
- Paid conversion.
- Churn by plan.

---

## 3. Technical Design and Architecture

### 3.1 Recommended Stack
| Layer | Choice |
|---|---|
| Frontend | Next.js 15, TypeScript, TailwindCSS, shadcn/ui |
| Backend | FastAPI (Python) |
| Database | PostgreSQL |
| Queue/Cache | Redis + Celery |
| Auth | JWT / Clerk / Supabase Auth |
| Billing | Razorpay |
| Vector | pgvector |
| Hosting | Vercel (FE), Railway/Render/Hetzner (BE), Neon/Supabase (DB) |

### 3.2 Architecture Pattern
Modular monolith in early stage with clean module boundaries for future microservice extraction.

Modules:
1. Auth Service
2. User Service
3. Exam Content Service
4. Question Bank Service
5. Test Engine
6. Analytics Service
7. Subscription Service
8. Admin CMS
9. AI Generation Worker

### 3.3 High-Level Architecture Diagram
```mermaid
flowchart LR
  U[User Browser] --> FE[Next.js Frontend]
  FE --> API[FastAPI Backend]
  API --> PG[(PostgreSQL)]
  API --> REDIS[(Redis)]
  API --> Q[Celery Queue]
  Q --> AIW[AI Worker]
  AIW --> LLM[Model APIs]
  API --> PAY[Razorpay]
```

---

## 4. Database and Data Model

### 4.1 Core Tables
`users`, `subscriptions`, `exams`, `subjects`, `topics`, `questions`, `question_tags`, `tests`, `test_attempts`, `attempt_answers`, `analytics`, `payments`, `generation_jobs`.

### 4.2 ERD Diagram
```mermaid
erDiagram
  users ||--o{ subscriptions : has
  users ||--o{ tests : creates
  users ||--o{ test_attempts : attempts
  users ||--o{ analytics : owns
  exams ||--o{ subjects : contains
  subjects ||--o{ topics : contains
  topics ||--o{ questions : has
  test_attempts ||--o{ attempt_answers : contains
  generation_jobs ||--o{ questions : generates
```

### 4.3 Data Principles
- Track user-level seen-question history.
- Keep question provenance and quality score.
- Ensure test submission and scoring are transactional.

---

## 5. Question Engine and AI Content Strategy

### 5.1 Question Types
- Statement based
- Assertion Reason
- Match the following
- Conceptual elimination
- Static GK
- Current affairs linked

### 5.2 Pipeline
Input Topic -> Prompt Template -> AI Generation -> Validation -> Deduplication -> Store -> Serve.

### 5.3 Can AI Generate UPSC-Quality MCQs?
Yes, when constrained with PYQ patterns, syllabus controls, prompt templates, and validation loops.  
No, if relying on raw prompting only.

### 5.4 Hybrid AI Cost Model
1. Pre-generated question bank  
2. Nightly batch generation  
3. Smart test assembly  
4. Premium live AI generation  

This model keeps margins high by minimizing real-time AI calls.

---

## 6. API Specification

### 6.1 Core Endpoints
- `POST /auth/signup`
- `POST /auth/login`
- `GET /subjects`
- `GET /topics/{subjectId}`
- `POST /tests/create`
- `POST /tests/submit`
- `GET /analytics/me`
- `GET /profile`
- `POST /subscribe`
- `POST /admin/generate-questions`

### 6.2 API Contract Reference
Full request/response payloads are maintained in `03-API-Spec.md`.

---

## 7. Frontend Product Design

### 7.1 Public Pages
- Landing
- Pricing
- About

### 7.2 App Pages
- Dashboard
- Subject
- Topic
- Test screen
- Results
- Analytics
- Subscription
- Profile

### 7.3 UX Rules for Exam Product
- Fast test start flow.
- Low-distraction attempt screen.
- Explanation-first results.
- Weak-topic action prompts.
- Daily habit reinforcement.

---

## 8. Business Model and Financials

### 8.1 Pricing
- Starter: INR 499/month
- Premium: INR 999/month
- Elite: INR 1499/month

### 8.2 Unit Economics Assumptions
- CAC: INR 700-1,400
- LTV/CAC target: >=3
- Gross margin target: >75%

### 8.3 Revenue Snapshot (Indicative)
- 100 users: ~INR 82,300 MRR
- 1,000 users: ~INR 8,23,000 MRR
- 10,000 users: ~INR 82,30,000 MRR

---

## 9. Cost Estimation

### 9.1 Solo Founder Monthly Infra
~INR 24,500 to INR 1,05,000 depending on traffic and AI usage.

### 9.2 Small Team Monthly Burn
~INR 3,05,000 to INR 7,60,000 including people plus infra.

Detailed tables are maintained in `04-Business-GTM-Costs.md`.

---

## 10. Go-To-Market (GTM) Plan

### 10.1 0 -> 100 Users
- Telegram communities
- Instagram reels
- YouTube shorts

### 10.2 100 -> 1000 Users
- Referrals
- Daily challenge
- Leaderboards

### 10.3 1000+ Users
- Affiliate mentors
- Influencer partnerships
- SEO topic pages

---

## 11. Risks and Mitigation

- Bad question quality -> multi-stage validation + review.
- High churn -> analytics-led revision and streak loops.
- AI cost spikes -> batch-first hybrid inference model.
- Low trust -> explanation quality and transparent standards.
- Copycats -> data moat and personalization depth.

---

## 12. 90-Day Execution Plan

### Month 1
MVP backend, auth, taxonomy, initial question bank.

### Month 2
Frontend test flow, scoring UX, payments, subscriptions.

### Month 3
Analytics, launch, GTM experiments, retention optimization.

---

## 13. 12-Month Scaling Roadmap

- Q1: UPSC prelims PMF.
- Q2: full mocks, PYQ mode, daily current affairs.
- Q3: mains answer writing pilot.
- Q4: first additional exam expansion.

---

## 14. Engineering Delivery Checklist

- [ ] PRD finalized  
- [ ] Architecture baseline approved  
- [ ] Schema + migrations implemented  
- [ ] API v1 implemented  
- [ ] Frontend core flows live  
- [ ] AI pipeline v1 operational  
- [ ] Payments and subscriptions enabled  
- [ ] Analytics v1 dashboard live  
- [ ] Monitoring, backup, and alerts configured  
- [ ] Beta launch checklist completed

---

## 15. Appendix

### Source Documents
- `01-PRD.md`
- `02-Technical-Design.md`
- `03-API-Spec.md`
- `04-Business-GTM-Costs.md`

### Google Docs Conversion
1. Upload this file to Google Drive.
2. Open with Google Docs.
3. Use Heading styles (`Heading 1`, `Heading 2`, `Heading 3`) for auto TOC.
4. Insert TOC from Google Docs (`Insert -> Table of contents`) for clickable navigation.

