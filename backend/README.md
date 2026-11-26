# Backend (FastAPI)

## Local dev

1. Create venv (already optional):
   - `python -m venv .venv`
2. Install:
   - `pip install -r requirements.txt`
3. Run:
   - `uvicorn app.main:app --reload --port 8000`

## Seed data

Ensure Postgres is running and dependencies are installed in the backend venv, then run:

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
python scripts/seed.py
```

Or without activating:

```powershell
.\venv\Scripts\python.exe scripts\seed.py
```

**macOS / Linux:**

```bash
source .venv/bin/activate   # or: source venv/bin/activate
python scripts/seed.py
```

**Docker (against compose Postgres):**

```bash
docker compose exec backend python scripts/seed.py
```

`scripts/seed.py` **wipes only the UPSC** question bank, then reseeds the UPSC catalogue, curated questions, and chapter notes. SSC CGL rows are left alone.

To **append** UPSC questions without deleting the current bank, see the section below.

### Multi-exam question banks

All exam MCQ banks live under `scripts/data/exams/<exam_code>/`:

```
scripts/data/exams/
  __init__.py                 # registry: get_exam_questions(code)
  common/quota_engine.py      # expand fact cards → ≥100 Q/chapter
  upsc/questions/             # UPSC Prelims bank + hi_bank.json + quota_fill/
  ssc_cgl/questions/          # SSC CGL Paper 1+2 + quota_fill + hi_bank.json
  ssc_cgl/notes/              # SSC chapter notes
```

**Quota fill (≥100 questions per chapter):** curated fact cards are remixed into
direct / statement / how-many / assertion–reason drills (and practice twists).
Regenerate card modules after syllabus catalogue changes:

```powershell
.\venv\Scripts\python.exe scripts\generate_quota_cards.py
.\venv\Scripts\python.exe scripts\append_questions.py          # UPSC append
.\venv\Scripts\python.exe scripts\seed_ssc_cgl.py              # SSC append
```

Previous-year style items carry `year`, `pattern=pyq`, and tags like `year-2019`
/ `appeared-upsc-cse-prelims-2019`. The practice UI shows a **PYQ · year** badge.

### Hindi (bilingual) fields

Every question supports English + Hindi stems/options (`question_text_hi`, `option_a_hi`…`option_d_hi`, `explanation_hi`). Practice / mock / target sets show both languages.

```powershell
# Generate/refresh Hindi banks (resumable; safe to re-run)
.\venv\Scripts\python.exe scripts\generate_hi_bank.py --exam all

# Push Hindi into DB without wiping English (also works for new exams)
.\venv\Scripts\python.exe scripts\sync_hindi.py --exam all
```

Optional: `--with-explanations` on generate to also translate explanations (slower).

### SSC CGL (Paper 1 + Paper 2)

Catalogue, questions, and notes live under `scripts/data/exams/ssc_cgl/` and do **not** modify UPSC material.

```powershell
# Append/upsert SSC CGL (safe to re-run; skips duplicate question texts)
.\venv\Scripts\python.exe scripts\seed_ssc_cgl.py

# Full SSC question reload only (UPSC untouched)
.\venv\Scripts\python.exe scripts\seed_ssc_cgl.py --wipe
```

Docker:

```bash
docker compose exec backend python scripts/seed_ssc_cgl.py
docker compose exec backend python scripts/seed_ssc_cgl.py --wipe
```

Structure:

- Catalogue: `seed_ssc_cgl_data.py` (exam code `ssc_cgl`)
- Questions: `scripts/data/exams/ssc_cgl/questions/` (`paper1`, `paper1_extra`, `paper2`, `paper2_extra`)
- Notes: `scripts/data/exams/ssc_cgl/notes/` (all Paper 1 & Paper 2 chapters)

Subject names must match `SUBJECT_TOPICS` in `seed_ssc_cgl_data.py` exactly.

### Additional exam packs (IBPS, CTET, CHSL, GD, NTPC, GATE, JEE, NEET, REET)

Syllabus catalogues, **medium-size** banks (~36–42 MCQs per chapter via curated facts remixed into exam patterns), and **chapter notes** for every topic.

Difficulty is tuned per paper (GD/CHSL class 10–12; IBPS Clerk medium; IBPS PO harder banking/DI; GATE/JEE/NEET undergraduate or NCERT-advanced; CTET/REET pedagogy).

```powershell
.\venv\Scripts\python.exe scripts\seed_exam_pack.py
.\venv\Scripts\python.exe scripts\seed_exam_pack.py --exam jee
.\venv\Scripts\python.exe scripts\seed_exam_pack.py --wipe
```

Docker:

```bash
docker compose exec backend python scripts/seed_exam_pack.py
docker compose exec backend python scripts/seed_exam_pack.py --exam ibps_po
```

Exam codes: `ibps_clerk`, `ibps_po`, `ctet`, `ssc_chsl`, `ssc_gd`, `rrb_ntpc`, `gate`, `jee`, `neet`, `reet`.

Content lives under `scripts/data/exams/` (`banking_ssc_rail.py`, `teaching/`, `gate/`, `stem/`, plus shared `common/aptitude/`). These seeds do **not** wipe UPSC, SSC CGL, or GK.

### Shared GK hub + Current Affairs desk

Cross-exam GK lives in a dedicated catalogue (`exam.code = gk`) and student pages `/app/gk` and `/app/current-affairs`. It does **not** add a GK subject to UPSC/SSC catalogues.

```powershell
# Catalogue + notes + bilingual MCQs + CA source/article links (UPSC/SSC untouched)
.\venv\Scripts\python.exe scripts\seed_gk.py

# Optional full GK question reload only
.\venv\Scripts\python.exe scripts\seed_gk.py --wipe

# CA links only
.\venv\Scripts\python.exe seed_current_affairs.py

# Daily CA ingest (RSS metadata + URLs, no article bodies)
.\venv\Scripts\python.exe -m app.workers.current_affairs_ingest
.\venv\Scripts\python.exe -m app.workers.current_affairs_ingest --dry-run
```

Logged-in users get **full** access to `gk` (see `SHARED_FREE_FULL_ACCESS_CODES` in `app/core/entitlements.py`). Hindi fields ship with the GK seed; optional later polish:

```powershell
.\venv\Scripts\python.exe scripts\generate_hi_bank.py --exam gk
.\venv\Scripts\python.exe scripts\sync_hindi.py --exam gk
```

**Daily CA runbook (IST morning):**

1. Cron: `python -m app.workers.current_affairs_ingest` after 06:30 IST.
2. Worker pulls RSS from PIB / PRS / Down To Earth / UN / WHO / IMF / ISRO.
3. Keyword filter keeps exam-relevant titles; entertainment noise is dropped.
4. Rows store `title`, `summary`, `why_exam_relevant`, `url` — **never** scraped HTML.
5. Duplicate URLs are skipped. Items older than ~120 days (non-featured) are archived (`is_active=false`).
6. Editorial featured picks remain those seeded in `seed_current_affairs.py` until you flag new ones.

See [`docs/07-Current-Affairs-Pipeline.md`](../docs/07-Current-Affairs-Pipeline.md).

Notes UI supports Highlight (select text) and Clear; highlights are saved per chapter on the device.

> If you see `ModuleNotFoundError: No module named 'sqlalchemy'`, you are using system Python — activate `venv` first or use the venv's `python.exe` path above.

## Generating & appending new questions

Practice tests already pick a **random** sample from active questions in the DB for the chosen chapter (unseen questions preferred, then refill). Adding more rows only increases variety.

### 1. Create question text (Python)

1. Add a new module under `scripts/data/exams/upsc/questions/` (example: `batch3.py`) with a `build() -> list[dict]` function.
2. Use helpers from `scripts/data/exams/upsc/questions/patterns.py` so format matches Prelims patterns:
   - `direct(...)` — single-fact MCQ  
   - `which_statements(...)` — “1 and 2 only” style  
   - `how_many_statements(...)` — “How many are correct?”  
   - `match_list(...)` — Match List-I / List-II  
   - `assertion_reason(...)` — Assertion–Reason
3. Each question dict must include: `subject`, `topic` (exact catalogue names), `difficulty` (`easy`|`medium`|`hard`), `question_text`, `option_a`–`option_d`, `correct_option` (`A`–`D`), `explanation`. Optional Hindi: `question_text_hi`, `options_hi`, or regenerate via `generate_hi_bank.py`.
4. Keep difficulty mix and accuracy the same as existing banks (verify explanations against standard UPSC sources: Laxmikanth, NCERT, Spectrum, etc.).
5. Register the module in `scripts/data/exams/upsc/questions/__init__.py` inside `build_all_questions()` (import + `raw.extend(mod.build())`).

**Subject / topic names must match** `seed_upsc_data.py` (`SUBJECT_TOPICS`) exactly, e.g. `Science & Tech`, `Art and Culture`.

Optional: set `extra_topics=["Other Chapter"]` to cross-list the same question under another chapter of the same subject.

### 2. Append into the database (do not wipe)

From `backend/`:

```powershell
# Append everything new from the full bank (skips duplicates by topic + question_text)
.\venv\Scripts\python.exe scripts\append_questions.py

# Or append only the batch2 module
.\venv\Scripts\python.exe scripts\append_questions.py --batch2-only
```

Docker:

```bash
docker compose exec backend python scripts/append_questions.py
docker compose exec backend python scripts/append_questions.py --batch2-only
```

`append_questions.py` never deletes existing questions. Re-running is safe: already-present texts are skipped.

### 3. Full reset (only when intentional)

```powershell
.\venv\Scripts\python.exe scripts\seed.py
```

This wipes **UPSC** questions (and their attempt answers) only, then reloads the UPSC bank + notes. Use `scripts/seed_ssc_cgl.py --wipe` to reset SSC CGL questions.

## Demo account (no payment required)

On API startup (non-production), a dummy tester account is ensured automatically:

| Field | Value |
|-------|--------|
| Email | `demo@practica.app` |
| Password | `Demo@12345` |

This account has **all exam catalogues** unlocked. Use it to skip the paid signup flow while developing.

## Payments (Razorpay)

Production payments use **Razorpay** (UPI, cards, netbanking). Full setup checklist: [`docs/05-Payment-Gateway.md`](../docs/05-Payment-Gateway.md).

Copy [`backend/.env.example`](.env.example) → `.env` and set:

```bash
PAYMENT_PROVIDER=auto          # mock | razorpay | auto
RAZORPAY_KEY_ID=rzp_test_...
RAZORPAY_KEY_SECRET=...
RAZORPAY_WEBHOOK_SECRET=...    # production webhook
```

Without Razorpay keys, the API runs a **mock** provider (no real charge). Checkout APIs:

| Step | Endpoint |
|------|----------|
| Create order | `POST /api/v1/billing/checkout/create` |
| Mock pay (dev) | `POST /api/v1/billing/checkout/mock-confirm` |
| Verify + unlock | `POST /api/v1/billing/checkout/verify` |
| Webhook | `POST /api/v1/billing/webhooks/razorpay` |

SKUs: `exam_single` (₹500 + exam code) or `exam_all` (₹1000).

Legacy `POST /auth/signup-paid` (raw card/UPI fields) only works with mock provider outside production — prefer the checkout flow above.

## Tests

Uses an isolated Postgres database `practica_test` (created if missing). It never drops `upsc_practice_ai`.

```powershell
cd backend
.\venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\venv\Scripts\python.exe -m pytest
```

Slices:

```powershell
.\venv\Scripts\python.exe -m pytest tests/unit
.\venv\Scripts\python.exe -m pytest tests/auth tests/entitlements tests/security
.\venv\Scripts\python.exe -m pytest tests/exams tests/payments
.\venv\Scripts\python.exe -m pytest --cov=app --cov-report=term
```

Load / latency (API must be running; uses the demo account by default):

```powershell
.\venv\Scripts\python.exe scripts\perf_measure.py --host http://127.0.0.1:8000 --users 10,25,50 --duration 15
.\venv\Scripts\python.exe -m locust -f locustfile.py --headless -u 10 -r 2 -t 30s --host http://127.0.0.1:8000
```

Audit report: `docs/engineering/PRACTICA_ENGINEERING_AUDIT.md`

