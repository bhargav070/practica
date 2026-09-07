# Notes CDN Plan — Static study notes at scale (low cost, low latency)

**Yes — CDN is the right place for static notes.**

Notes are read-heavy, change rarely, and every authenticated student should access them. Serving JSON/HTML/Markdown (or rendered HTML) from object storage + CDN is cheaper and faster than reading the same blobs from Postgres on every request.

This doc is a practical, minimum-cost setup that still handles large concurrent read traffic without high latency in India.

---

## 1. Why CDN beats DB for notes

| Concern | Postgres notes rows | Object storage + CDN |
|--------|---------------------|----------------------|
| Latency | App → DB round-trip every read | Edge cache near student (often <50–100ms TTFB in India) |
| Cost at scale | DB IOPS + connection pressure | Cheap GETs; free egress tiers on many CDNs |
| Scaling | Vertical DB / read replicas | Automatic edge cache |
| Content model | Good for admin editing | Perfect once published/static |
| Auth | Easy server-side | Signed URLs or public read + app metadata |

**Recommended hybrid (MVP → scale):**

1. **Keep metadata in Postgres** (topic_id, title, summary, reading_time, `cdn_path`, `version`, `updated_at`).
2. **Store note body on object storage** (R2 / S3 / GCS) as versioned JSON or Markdown.
3. **Serve body via CDN**. API returns metadata + CDN URL; SPA fetches the body from CDN.
4. Optional later: pre-render HTML on publish for even faster first paint.

Do **not** put the full note body in the DB long-term if usage is high.

---

## 2. Target architecture

```mermaid
flowchart LR
  Admin[Admin / seed scripts] --> API[FastAPI]
  API --> PG[(Postgres metadata)]
  API --> Store[(R2 / S3 bucket)]
  Store --> CDN[Cloudflare CDN]
  Student[SPA] --> API
  Student --> CDN
```

**Request flow (student):**

1. `GET /api/v1/topics/{id}/notes` → `{ title, summary, cdn_url, version }` (auth required; no body).
2. Browser `GET cdn_url` → cached note JSON/HTML.
3. SPA renders notes locally.

---

## 3. Minimum-cost stack (India-first)

### Preferred (best ₹ / GB + latency)

| Piece | Choice | Why |
|-------|--------|-----|
| Object storage | **Cloudflare R2** | S3-compatible; **no egress fees** to Cloudflare CDN |
| CDN | **Cloudflare** (same account) | Global edge; India PoPs; free tier is enough early |
| DNS | Cloudflare | Easy custom domain `cdn.practica.app` |
| Optional images | R2 + Cloudflare Images / plain WebP on R2 | Diagrams in notes |

### Solid alternatives

- **AWS S3 + CloudFront** — mature; watch egress cost.
- **Bunny.net Storage + Pull Zone** — very cheap, good for India/Asia.
- **Backblaze B2 + Cloudflare** — cheap storage; pair carefully with egress rules.

**Start with Cloudflare R2 + Cloudflare CDN** unless you already live in AWS.

---

## 4. Cost sketch (order of magnitude)

Assumptions: note JSON ~50–150 KB gzipped; student opens ~10 notes/day.

| Stage | Monthly notes GETs (approx) | Rough CDN/storage cost |
|-------|----------------------------|-------------------------|
| 1k MAU | ~300k GETs | Often **within free / <$5** on R2+CF |
| 10k MAU | ~3M GETs | Still low single digits–low tens USD with caching |
| 100k MAU | ~30M GETs | Still far cheaper than DB read load for same traffic |

**DB stays cheap** because it only serves tiny metadata rows.

Cache hit ratio matters: set long `Cache-Control` with versioned paths so publishes bust cache without short TTLs.

---

## 5. Object layout (versioned paths)

```
notes/
  {exam_code}/
    {subject_slug}/
      {topic_slug}/
        v{version}.json
        latest.json   # optional pointer or overwrite carefully
```

Example public URL:

`https://cdn.practica.app/notes/upsc/polity/fundamental-rights/v12.json`

**Rules**

- Immutable version files (`v12.json`) — max cache forever.
- On publish: upload `v{n+1}.json`, update Postgres `cdn_path` + `version`.
- Never mutate an old version URL.

Payload example:

```json
{
  "topic_id": "...",
  "title": "Fundamental Rights",
  "summary": "...",
  "reading_time_min": 8,
  "content_blocks": [ ... ],
  "version": 12,
  "updated_at": "2026-08-07T00:00:00Z"
}
```

---

## 6. Setup steps (Cloudflare R2 — lowest friction)

### A. Cloudflare account & domain

1. Create Cloudflare account; add `practica.app` (or your domain).
2. Enable R2 (Workers & Pages → R2).

### B. Create bucket

1. R2 → **Create bucket** → name e.g. `practica-notes-prod`.
2. Location: Automatic (Cloudflare routes).

### C. Public access via custom domain (recommended)

1. R2 bucket → **Settings → Public access → Custom Domains**.
2. Attach `cdn.practica.app`.
3. Cloudflare provisions the CDN in front of R2.

Alternatively: R2 public bucket URL for staging only — use custom domain in production.

### D. API tokens for uploads (server only)

1. R2 → **Manage R2 API Tokens** → Create token with Object Read & Write on `practica-notes-prod`.
2. Store in backend secrets (never in frontend):

```bash
NOTES_CDN_BASE_URL=https://cdn.practica.app
NOTES_S3_ENDPOINT=https://<ACCOUNT_ID>.r2.cloudflarestorage.com
NOTES_S3_BUCKET=practica-notes-prod
NOTES_S3_ACCESS_KEY_ID=...
NOTES_S3_SECRET_ACCESS_KEY=...
NOTES_S3_REGION=auto
```

### E. Upload tool (MVP)

- Seed script / admin endpoint using `boto3` (S3 API) against R2 endpoint.
- On publish:
  1. Serialize note JSON.
  2. `put_object` to versioned key.
  3. Update `topic_notes.cdn_path`, `version`, clear or shrink `content_blocks` in DB (optional keep for admin preview).

### F. Cache headers

When uploading:

```
Cache-Control: public, max-age=31536000, immutable
Content-Type: application/json; charset=utf-8
Content-Encoding: gzip   # if you gzip before upload
```

### G. SPA change

1. Notes API returns `cdn_url`.
2. Frontend `fetch(cdn_url)` (CORS: allow your SPA origin on the R2 custom domain / Cloudflare CORS policy).
3. Keep auth only on the metadata API (notes remain “for logged-in students” at product level; body URLs are hard to guess if you use unguessable keys, or use short-lived signed URLs if you need stricter control).

### H. CORS for browser fetch

Cloudflare → R2 custom domain / Transform Rules, or bucket CORS:

```json
[
  {
    "AllowedOrigins": ["https://app.practica.app", "http://localhost:8080"],
    "AllowedMethods": ["GET", "HEAD"],
    "AllowedHeaders": ["*"],
    "MaxAgeSeconds": 86400
  }
]
```

---

## 7. Security options (pick by stage)

| Stage | Approach |
|-------|----------|
| MVP | Public versioned URLs + obscure paths; metadata API requires login |
| Growth | Cloudflare Access / Worker that checks a short-lived JWT cookie before proxying R2 |
| Strict | Signed URLs (5–15 min) generated by API; no public listing |

For Practica MVP, **public immutable CDN URLs + authenticated metadata API** is enough: notes are study content, not secret PII. Tighten later if piracy becomes material.

---

## 8. Migration plan from current DB notes

Today: `topic_notes.content_blocks` in Postgres (`modules/notes`).

**Phase 1 — dual write (1–2 days)**

1. Add columns: `cdn_path`, `content_version`, `body_storage` (`db` | `cdn`).
2. Publish job copies body → R2; sets `cdn_path`.
3. API still can fall back to DB body if CDN miss.

**Phase 2 — CDN primary**

1. API returns `cdn_url` only.
2. SPA loads body from CDN.
3. Stop returning large `content_blocks` from API (bandwidth win).

**Phase 3 — DB trim**

1. Null out `content_blocks` in DB (keep title/summary).
2. Admin loads body from CDN for editing → republish new version.

---

## 9. Ops checklist

- [ ] Custom domain `cdn.practica.app` with HTTPS
- [ ] Versioned keys + long cache
- [ ] Upload credentials only on API / CI
- [ ] CORS locked to SPA origins
- [ ] Monitor R2 class A/B ops + Cloudflare analytics
- [ ] Backup: R2 object lifecycle / periodic sync to a second bucket
- [ ] Publish pipeline in CI for seed notes

---

## 10. What not to do

- Do not stream every note through FastAPI as a proxy long-term (you pay app CPU + bandwidth twice).
- Do not use short TTLs on immutable versioned files.
- Do not put secrets or PII inside note JSON on a public CDN.
- Do not rely on Postgres TOAST for megabytes of markdown at 10k+ concurrent readers.

---

## 11. Success criteria

- p95 note body load (CDN) **under ~200ms** for major Indian cities on warm cache.
- Notes traffic does **not** show up as a top Postgres load source.
- Monthly notes infra cost stays **negligible vs AI + DB** even at 10k–100k users.

When ready to implement in code: add `cdn_path` migration, R2 uploader in `backend/scripts`, and switch `modules/notes` responses to metadata + `cdn_url`.
