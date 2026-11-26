# Engineering Audit Summary

**Verdict: READY WITH FIXES** — *not “scalable because tests pass.”* On this machine, one Uvicorn worker is comfortable around 25–50 concurrent mixed-read users, and falls apart by 250. 

- **Full write-up:** `docs/engineering/PRACTICA_ENGINEERING_AUDIT.md`
- **Live summary:** Practica engineering audit (a canvas beside chat)

---

## 📊 Results

### Test Execution & Coverage

- **Tests created:** ~107 new automated tests (backend suite plus a few frontend RTL tests). Previously there was essentially one health check and a placeholder.
- **Tests executed:** 108 (102 backend + 6 frontend).
- **Passed / Failed / Skipped:** 108 / 0 / 0 *(after the P0/P1 fixes below)*.
- **Backend coverage:** 71% of `app/` (`pytest --cov=app`). Not 100%; ingest worker and most mission-set generation are thin.
- **Frontend coverage:** Not measured (no coverage reporter). 6 tests passed.



### 🐛 Bugs & Security



#### Critical Bugs Found

- Unauthenticated admin writes.
- Free users could start locked-subject tests via `POST /tests/create-topic`.
- Live-looking Google secrets in `.env.example`.
- Concurrent `GET /exams` could 500 on `exams.code`.
- Duplicate practice submits inflated analytics.



#### Bugs Fixed

- Admin `X-Admin-Key` (fail closed if unset).
- Entitlement checks on legacy `create-topic`.
- Duplicate practice submit $
ightarrow$ 409.
- Catalogue insert race handled.
- OAuth debug prints removed.
- `.env.example` secrets stripped.
- Razorpay errors no longer echo internals.



#### Security Issues Remaining

- IDOR on tests/attempts/plans rejected in tests.
- JWT in `localStorage`.
- No rate limits.
- Unauthenticated `/legacy/*` catalogue reads.
- Notes for locked catalogues still readable if logged in.
- **Action Item:** Rotate the Google OAuth client if that `.env.example` was ever pushed or shared.

---



## ⚡ Performance & Scale



### Performance Bottlenecks

- Single Uvicorn worker + SQLAlchemy pool (10+20).
- Write-on-read exam catalogue.
- Heavy analytics/subject SQL as history grows.
- 1.07 MB JS bundle (311 kB gzip) with no route splitting.



### Concurrency & Latency

- **Max concurrent users tested:** 250 *(500/1000 not run — already failing)*.
- **Error / timeout rate:** ~0.2% at 10 (catalogue race, since fixed); 0% at 25–100; 56% timeouts at 250.
- **Estimated safe concurrency (this box only):** ~25–50 concurrent active mixed-read sessions with p95 under ~600 ms. *Note: That is not registered users, DAU, or MAU. DAU/MAU cannot be inferred from this run.*



#### Latency Metrics (Mixed GET journey, local `practica_test`, 1 worker)


| Users   | p95     | p99     |
| ------- | ------- | ------- |
| **10**  | 165 ms  | 921 ms  |
| **25**  | 598 ms  | 1165 ms |
| **50**  | 480 ms  | 1041 ms |
| **100** | 2302 ms | 2944 ms |
| **250** | 2358 ms | 3310 ms |


---



## 🏗️ System Architecture Observations

- **Database:** Pool max 30 connections/process; Alembic cannot upgrade head on an empty DB (no baseline revision). Analytics will get expensive without aggregation as attempts grow.
- **Redis:** OTP only. Fail-open to in-memory if Redis is down (fine for one process; wrong for multiple workers). Not a load bottleneck here.
- **Frontend:** No code splitting; tokens in `localStorage`; vitest covers persist + protected route only — no Playwright E2E.



### 🟢 Recommended Changes

- 2–4 Uvicorn workers behind TLS nginx.
- Rate limits.
- Real secrets management.
- Alembic bootstrap story.
- Re-measure on the real VM.



### 🔴 NOT Recommended

- Kubernetes, Kafka, microservices, Celery, Elasticsearch. *The measured limit is one process and a small pool, not a need for a distributed platform.*

---



## 🚀 Final Assessment

- **Production readiness:** **READY WITH FIXES** for a closed/beta launch after the checklist in the report — *not for an unthrottled public launch.*



### 📋 Next Steps

1. Rotate OAuth/JWT/admin/webhook secrets.
2. Set `ENVIRONMENT=production` (no mock confirm, no demo account).
3. Enforce HTTPS + tight CORS.
4. Rate-limit login/OTP/checkout.
5. Document or add an Alembic baseline.
6. Deploy with multiple workers.
7. Run `scripts/perf_measure.py` on that host.

