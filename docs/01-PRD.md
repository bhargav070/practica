# PRD - UPSC Practice AI (Phase 1)

## 1. Product Vision

Build the most effective **practice-first** preparation platform for Indian competitive exams, starting with **UPSC CSE Prelims**.

Long-term position:  
**Duolingo + Testbook + Analytics + AI Tutor for Indian Government Exams**

## 2. Problem Statement

Most aspirants currently use lecture-heavy, PDF-heavy platforms. Their key gap is not content availability, but:

- insufficient high-quality targeted practice,
- weak feedback loops,
- poor diagnosis of weak areas,
- no intelligent revision sequencing.

UPSC Practice AI solves this through test-centric preparation and adaptive analytics.

## 3. Why UPSC Prelims First

- **Serious, premium user base:** aspirants have high intent and discipline.
- **Stronger willingness to pay:** measurable outcomes are valued.
- **MCQ-native exam stage:** easy to evaluate objectively.
- **Structured syllabus:** easier to build robust topic taxonomy.
- **Retention-friendly habit loops:** daily tests, streaks, and accuracy tracking.
- **Expansion path:** architecture can be reused for State PSC and other MCQ-heavy exams.

## 4. Scope

### 4.1 In Scope (Phase 1)

- Web app only.
- UPSC CSE Prelims only.
- Subject and topic-wise practice set generation.
- Set sizes: 10, 30, 50 questions.
- Timer-based test attempt.
- Results with score, explanations, weak-topic analysis, and accuracy.
- Daily streak tracking.

### 4.2 Out of Scope (Phase 1)

- UPSC Mains answer writing.
- Multi-exam coverage.
- Native Android/iOS apps.
- Real-time AI generation for every request.

## 5. User Journey (Phase 1)

1. User signs up/logs in.
2. Selects UPSC CSE Prelims.
3. Selects subject:
   - Polity
   - History
   - Geography
   - Economy
   - Environment
   - Science
   - Current Affairs
4. Selects topic.
5. Creates test set (10/30/50).
6. Attempts with timer.
7. Submits.
8. Reviews score, answers, explanations, weak areas, accuracy.
9. Continues daily streak.

## 6. Product Goals (MVP)

- Deliver fast and reliable topic-wise practice.
- Provide exam-relevant explanations, not just answer keys.
- Build trust through quality and consistency.
- Improve retention through streak + measurable progress.
- Achieve profitable unit economics with hybrid AI cost model.

## 7. Core Features

### Must Have

- Auth (signup/login)
- Subject/topic browsing
- Test creation and attempt flow
- Scoring and explanation engine
- Basic analytics dashboard
- Streak tracking
- Subscription plan gating

### Should Have

- Topic recommendation based on weakness
- Retry incorrect questions mode
- Difficulty band control (easy/medium/hard mix)

## 8. Success Metrics

### Product Metrics

- Activation: % users attempting first test within 24h
- Weekly tests per active user
- Explanation engagement rate
- Weak-topic improvement trend
- D7 and D30 retention

### Business Metrics

- Trial/free to paid conversion
- ARPU by plan
- MRR growth
- Churn by plan
- Gross margin after AI and infra costs

## 9. Phased Roadmap

## Phase 1 (Current)

- UPSC CSE Prelims practice engine (topic-wise)
- 10/30/50 tests, analytics, streaks, basic subscriptions

## Phase 2

- Full mock tests
- PYQ mode
- Daily current affairs quizzes
- Leaderboards
- Subscription optimization

## Phase 3

- UPSC Mains answer writing
- Handwritten upload
- AI-based answer review and score estimate

## Phase 4

- Multi-exam expansion:
  - Rajasthan PSC
  - SSC
  - Banking
  - Railways
  - REET / teaching exams

## 10. Non-Functional Requirements

- Reliable timer and submission integrity.
- Fast API response for test creation/submission.
- Strong data consistency for scoring and analytics.
- Role-based access for admin content operations.
- Auditability of generated content and answer keys.

