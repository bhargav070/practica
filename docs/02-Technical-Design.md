# Technical Design - UPSC Practice AI

## 1. Architecture Strategy

Start with a **modular monolith** for speed and low operational complexity, while keeping module boundaries strict so services can be extracted later.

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

## 2. Recommended Stack

| Layer | Technology | Rationale |
|---|---|---|
| Frontend | Next.js 15 + TypeScript | SEO + SSR + developer velocity |
| UI | TailwindCSS + shadcn/ui | Fast production-ready component system |
| Backend | FastAPI (Python) | Strong fit for API + AI workflows |
| Database | PostgreSQL | Relational integrity, reliable analytics joins |
| Cache / Queue | Redis + Celery | Background jobs and low-latency cache |
| Auth | JWT / Clerk / Supabase Auth | Start simple, migrate if needed |
| Payments | Razorpay | Indian payment rails and subscriptions |
| Hosting FE | Vercel | Easy frontend CI/CD |
| Hosting BE | Render / Railway / Hetzner | Cost-flexible scaling |
| Managed DB | Neon / Supabase Postgres | Backups + operations simplicity |
| Vector | pgvector | Semantic dedupe and retrieval |

## 3. High-Level Architecture

```mermaid
flowchart LR
  U[Browser] --> FE[Next.js App]
  FE --> API[FastAPI Backend]

  API --> AUTH[Auth]
  API --> USER[User Service]
  API --> CONTENT[Exam Content]
  API --> QB[Question Bank]
  API --> TE[Test Engine]
  API --> AN[Analytics]
  API --> SUB[Subscription]
  API --> ADMIN[Admin CMS]

  AUTH --> PG[(PostgreSQL)]
  USER --> PG
  CONTENT --> PG
  QB --> PG
  TE --> PG
  AN --> PG
  SUB --> PG
  ADMIN --> PG

  API --> REDIS[(Redis)]
  API --> Q[Celery Queue]
  Q --> AIW[AI Generation Worker]
  AIW --> LLM[Model APIs]
  AIW --> PG
  SUB --> PAY[Razorpay]
```

## 4. User Flow

```mermaid
flowchart TD
  A[Signup/Login] --> B[Choose Exam]
  B --> C[Choose Subject]
  C --> D[Choose Topic]
  D --> E[Create Test 10/30/50]
  E --> F[Attempt with Timer]
  F --> G[Submit]
  G --> H[Score + Explanations]
  H --> I[Weak Topic Analytics]
  I --> J[Daily Streak]
```

## 5. Database Flow (Attempt Lifecycle)

```mermaid
sequenceDiagram
  participant User
  participant FE
  participant API
  participant DB as PostgreSQL

  User->>FE: Start test
  FE->>API: POST /tests/create
  API->>DB: Select unseen questions + create test
  DB-->>API: test_id + questions
  API-->>FE: test payload

  User->>FE: Submit answers
  FE->>API: POST /tests/submit
  API->>DB: Save attempt and answers
  API->>DB: Compute score and analytics
  DB-->>API: result summary
  API-->>FE: score, explanations, weak topics
```

## 6. AI Question Generation Pipeline

```mermaid
flowchart LR
  IN[Topic Blueprint] --> PR[Prompt Builder]
  PR --> GEN[AI Generation]
  GEN --> SCHEMA[Schema Validation]
  SCHEMA --> QUAL[Quality Rubric]
  QUAL --> DEDUPE[Hash + Vector Dedupe]
  DEDUPE --> REVIEW[Human Spot Review]
  REVIEW --> STORE[Question Store]
  STORE --> SERVE[Test Assembly Engine]
```

## 7. AI Quality Positioning

### Can AI generate UPSC-quality MCQs?

**Yes**, when guided by:

- PYQ-style patterns
- syllabus constraints
- strict prompt templates
- schema and quality validators
- dedupe + review loop

**No**, when using raw one-shot prompting without controls.

## 8. Question Freshness Strategy

- Keep a large pre-generated question bank.
- Use user-level seen-question exclusion.
- Run nightly generation for high-demand topics.
- Re-rank by quality score and relevance.
- Retire weak questions using feedback/metrics.

## 9. Mutation Engine Strategy

Generate variants from one concept by changing:

- framing style (fact/direct/elimination),
- distractor composition,
- context depth,
- question type conversion (statement to assertion-reason etc.).

This increases depth without obvious repetition.

## 10. PostgreSQL Schema (Core)

Tables:

- users
- subscriptions
- exams
- subjects
- topics
- questions
- question_tags
- tests
- test_attempts
- attempt_answers
- analytics
- payments
- generation_jobs

## 11. ERD

```mermaid
erDiagram
  users ||--o{ subscriptions : has
  users ||--o{ tests : creates
  users ||--o{ test_attempts : attempts
  users ||--o{ analytics : owns
  users ||--o{ payments : makes

  exams ||--o{ subjects : contains
  subjects ||--o{ topics : contains
  topics ||--o{ questions : has

  questions ||--o{ question_tags : tagged
  tests ||--o{ test_attempts : has
  test_attempts ||--o{ attempt_answers : contains
  generation_jobs ||--o{ questions : generates
```

## 12. DevOps and Deployment Plan

Environments:

- `dev`
- `staging`
- `prod`

CI/CD:

1. Lint + unit tests
2. Build web and api
3. Run DB migration checks
4. Deploy to staging
5. Smoke test
6. Promote to production

Ops essentials:

- daily backups
- Sentry/error tracking
- API rate limiting
- audit logs for admin operations
- secrets management

