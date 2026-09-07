# Current Affairs pipeline

Daily news for UPSC / RPSC-style exams is **dynamic**. Practica stores **metadata + outbound URLs**, not full article copies.

## Student surface

`/app/current-affairs` is a discovery desk: how to read CA, relevance filters, featured picks, trusted sources, weekly rails, and a persistent “do not stop here” disclaimer. Practice CA under UPSC/SSC catalogues is unchanged.

## Data

Tables (see Alembic `20260807_0005`):

- `current_affairs_items` — title, summary, why_exam_relevant, url, source, category, region, dates, featured/active flags
- `current_affairs_sources` — trusted library (PIB, PRS, explainers, state portal, UN/WHO, …)

API: `GET /api/v1/current-affairs?category=&region=&limit=` (auth required).

## Daily ingest (V1 stub)

```bash
cd backend
python -m app.workers.current_affairs_ingest
python -m app.workers.current_affairs_ingest --dry-run
```

Suggested cron (IST): `30 6 * * *` from the backend venv.

Flow:

1. Fetch RSS (titles + links only).
2. Keep items matching scheme / bill / RBI / climate / Rajasthan / orgs / missions keywords.
3. Drop entertainment noise.
4. Upsert by unique `url`.
5. Archive non-featured items older than ~120 days from the live list.

Later: optional LLM enrichment of `summary` / `why_exam_relevant`, and optional 5 MCQs/day into the GK topic **Rajasthan Current Snapshot**.
