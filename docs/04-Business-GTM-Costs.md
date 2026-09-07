# Business Model, GTM, Costs, and Scaling Plan

## 1. Monetization Strategy

Plans:

- **Free**: INR 0 — 2 subjects, top 3 chapters, 1 mock, notes, create mission (sets locked)
- **Paid (per course)**: INR 500 — full access to one exam catalogue (stackable)
- **Premium**: INR 1,500 — all exam catalogues

Recommended gating:

- Free: conversion funnel + trust via notes and limited practice
- Paid: full practice / mocks / mission exercise for purchased course(s)
- Premium: every catalogue unlocked

## 2. Revenue Projection

Assumed paying mix (of converted users):

- Paid (single): 65%
- Premium: 35%

Weighted ARPU among payers:

- `0.65*500 + 0.35*1500 = INR 850`

(Free users sit above this funnel; conversion rate drives MRR more than list price.)

## 3. Unit Economics Assumptions

- CAC blended (early stage): INR 700 to INR 1,400
- Monthly churn (paid cohorts):
  - Paid (single course): 10 to 12%
  - Premium: 5 to 8%
- Approx LTV formula:
  - `LTV ~= ARPU / monthly churn`
  - Example: INR 850 / 0.09 ~= INR 9,400

Target:

- LTV/CAC >= 3
- Gross margin > 75%

## 4. AI Cost Strategy (Hybrid Model)

### Layer 1: Pre-generated Question Bank

- Most requests served from stored validated MCQs.
- Very low marginal inference cost.

### Layer 2: Nightly Batch Generation

- Generate new MCQs offline by topic demand.
- Control quality and cost with throughput limits.

### Layer 3: Smart Test Assembly

- Real-time personalization by selecting unseen/relevant items.
- No AI call required for most sessions.

### Layer 4: Premium Live AI

- Reserved for paid upper tiers only.
- Enhances value without damaging margins.

Why financially superior:

- predictable COGS,
- lower real-time latency dependency,
- supports scale before large infra cost spikes.

## 5. Cost Estimation (India 2026)

### 5.1 Solo Founder Monthly Infra

| Item | Range (INR / month) |
|---|---:|
| Frontend hosting | 2,000 - 6,000 |
| Backend hosting | 4,000 - 15,000 |
| Managed Postgres | 3,000 - 12,000 |
| Redis / queue | 2,000 - 8,000 |
| AI API usage | 8,000 - 40,000 |
| Monitoring / logs | 2,000 - 8,000 |
| Email/SMS | 1,500 - 6,000 |
| Misc/CDN/storage | 2,000 - 10,000 |
| **Total** | **24,500 - 105,000** |

### 5.2 Small Team Monthly Cost

| Team Item | Range (INR / month) |
|---|---:|
| Frontend Dev | 80,000 - 180,000 |
| Backend Dev | 100,000 - 220,000 |
| Designer | 50,000 - 120,000 |
| QA | 35,000 - 90,000 |
| Infra + tools | 40,000 - 150,000 |
| **Total** | **305,000 - 760,000** |

## 6. Go-To-Market Strategy

## Stage A: 0 to 100 Users

- Telegram UPSC groups with daily free challenge
- Instagram Reels + YouTube Shorts for concept-led question hooks
- Founder-led onboarding sessions and feedback loops

## Stage B: 100 to 1,000 Users

- Referral program (trial unlocks)
- Daily challenge and rank board
- Gamified streak and “improvement score”

## Stage C: 1,000+

- Mentor/coach affiliate model
- Influencer partnerships with co-branded test packs
- SEO program for topic-based MCQ pages

## 7. Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Bad question quality | Validation + dedupe + human spot QA + user reporting |
| High churn | Better feedback loops, streak mechanics, and weak-topic plans |
| AI cost escalation | Batch-first architecture and premium live AI gating |
| Low trust | Transparent answer explanations and source discipline |
| Copycats | Data moat via personalization and learning analytics |

## 8. 90-Day Founder Execution Plan

## Month 1

- Build backend MVP foundations.
- Implement auth, taxonomy, question storage.
- Create first validated question bank.

## Month 2

- Build frontend test-taking and result flow.
- Integrate subscriptions and payment gateway.
- Ship analytics basics.

## Month 3

- Launch beta publicly.
- Run GTM experiments.
- Improve retention loops and pricing conversion.

## 9. 12-Month Scaling Roadmap

## Quarter 1

- UPSC prelims PMF: quality and retention.

## Quarter 2

- Add full mocks, PYQ mode, current affairs quizzes, leaderboard.

## Quarter 3

- Pilot mains answer writing and AI feedback.

## Quarter 4

- Expand to first additional exam track (State PSC).

