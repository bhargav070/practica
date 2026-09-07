# Development Roadmap

Estimates: **Low** (hours–1 day), **Medium** (days), **High** (week+).  
Interview value: whether a backend interviewer is likely to care.

---

## Phase 1 — MVP hardening (before any public deploy)

| Item | Why | What changes | Complexity | Dependencies | Interview value |
| ---- | --- | ------------ | ---------- | ------------ | --------------- |
| Lock down `/admin/questions*` | Open write API | Auth (admin JWT or secret) or delete routes | Low | Admin identity | High (security) |
| Call `/auth/logout` from SPA | Refresh remains valid | `auth-context` logout | Low | None | Medium |
| Disable `debug_otp` outside console/local | OTP leak in JSON | `email_otp` / router | Low | None | Medium |
| Idempotent test submit | Double-click / retry duplicates attempts | Unique constraint or `tests.status` | Medium | Migration | High |
| Persist in-progress answers + remaining time | Refresh wipes the sitting | `test_progress` table or JSON on `tests` | Medium | Migration, Practice.tsx | High |
| Rate-limit login/OTP | Brute force / OTP spam | Slowapi or nginx | Medium | Redis | Medium |
| Fix/remove unauthenticated `/legacy/*` | Catalogue leak | Auth or drop | Low | Check unused | Medium |
| Seed vs wipe runbook | Analytics break on reseed | Document; avoid CASCADE deletes of attempts | Low | None | Low |
| Align root README with Vite | Onboarding lies | README | Low | None | Low |
| Entitlement tests | Easy to regress 402 rules | pytest | Medium | Test DB | High |
| Scoring tests | Core business logic | pytest fixtures | Medium | Test DB | High |

---

## Phase 2 — Deployment

| Item | Why | What changes | Complexity | Dependencies | Interview value |
| ---- | --- | ------------ | ---------- | ------------ | --------------- |
| Host API + Postgres | Resume “deployed” only after this | Fly/Render/Railway/VM | Medium | Secrets | Medium |
| Host SPA | Users need HTTPS UI | Vercel/Netlify/nginx static | Medium | CORS origins | Medium |
| Production env | Demo user, weak JWT | `ENVIRONMENT=production`, no auto demo, strong secret | Low | Phase 2 host | High |
| Alembic-only schema | `create_all` + schema_compat drift | Disable auto create; migrate | Medium | Backups | High |
| Real SMTP/Resend | OTP must arrive | Env | Low | DNS/SPF | Low |
| Razorpay live keys + webhook HTTPS | Real money | `05-Payment-Gateway.md` checklist | Medium | Legal/KYC | Medium |
| TLS + secure cookies (if you move JWT) | Basic prod hygiene | nginx/caddy | Medium | Auth change | Medium |
| Frontend in Docker/CI | Reproducible builds | Dockerfile, GitHub Actions | Medium | None | Medium |

Deployment is **not** required to *mention* the project, but **is** required before Version 2 resume bullets.

---

## Phase 3 — Backend engineering improvements

| Item | Why | What changes | Complexity | Dependencies | Interview value |
| ---- | --- | ------------ | ---------- | ------------ | --------------- |
| Association table for test questions | Integrity vs JSON list | Migration + dual-write | High | Submit path | Medium |
| Negative marking per exam | Match UPSC | `exam_patterns` + submit | Medium | Product decision | Medium |
| Structured logging (use `structlog` or drop dep) | Debug prod | middleware | Low | None | Low |
| Pagination on history/analytics | Won’t hurt yet | APIs | Low | None | Low |
| Connection pool / timeouts already exist | Don’t over-optimize | — | — | Profile first | Don’t fake |
| Checkout payment-id uniqueness | Double fulfill | Inspect/add unique | Medium | Billing | High |
| Replace `NOT IN` unseen query if slow | Scale later | Anti-join / random sample | Medium | Explain plan | Medium |

Do **not** add Kafka/k8s for interview theater.

---

## Phase 4 — Current-affairs improvements

See `08-current-affairs-future-roadmap.md`.

| Item | Why | Complexity | Interview value |
| ---- | --- | ---------- | --------------- |
| Cron ingest + ingest_runs | Feed freshness | Medium | Medium (integration) |
| User save + read | Personalization without AI | Medium | Medium |
| User notes | Sticky revision | Medium | Low–medium |
| Question↔article link + manual MCQs | Practice loop | Medium | Medium |
| LLM drafts + review + caps | Only after quality process | High | High **if** honest about review |

---

## Phase 5 — Advanced (realistic)

- More exam catalogues via the existing seed layout (`scripts/data/exams/<code>/`).
- PYQ as first-class filter (tags already exist).
- Notes CDN when Postgres payload hurts (`docs/06-Notes-CDN-Plan.md`).
- Native apps: **not** soon; reuse API.

Skip: Mains handwriting AI, live adaptive LLM per request, leaderboards at scale, until core trust/testing/deploy exist.
