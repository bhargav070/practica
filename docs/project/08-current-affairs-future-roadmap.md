# Current Affairs — Future Roadmap

**Status of this document:** design notes. None of the numbered product features below exist in the database or API today except (1) fetch/store of **metadata + URL** and a read-only feed.

**Today:** `GET /current-affairs`, tables `current_affairs_items` / `current_affairs_sources`, optional RSS worker. No user-article tables. No LLM in the API.

---

## 1. Fetching current-affairs articles

**Problem:** Exam news changes daily; manual seed does not scale.

**How it could work:** Keep RSS (and maybe official sitemap/Atom) ingest. Optionally add PIB category feeds and a Rajasthan state feed. Continue **not** scraping full HTML (copyright, cost, staleness).

**DB:** Maybe `last_ingested_at` on sources; ingest run log table.

**Backend:** Harden worker (retries, per-feed metrics). Do not put fetch on the request path.

**Frontend:** None required for fetch.

**Build first:** Reliable cron + monitoring of insert counts.  
**Do not build yet:** Headless browser scraping, paywalled sites, “full newspaper” clones.

---

## 2. Storing articles

**Problem:** Need a stable id for save/quiz later.

**How:** Keep URL-unique metadata. Store `canonical_url`, `source_id` FK, `raw_title`, `ingested_at`. Still avoid full body.

**DB:** FK from items to sources; optional `external_id`.

**Build first:** Normalize source as FK.  
**Do not build yet:** Storing article HTML or PDFs.

---

## 3. Saving articles for individual users

**Problem:** Students want a personal reading list.

**How:** `user_saved_articles (user_id, item_id, created_at)` unique pair. API `POST/DELETE /current-affairs/{id}/save`, `GET /current-affairs/saved`.

**Frontend:** Bookmark control on cards; Saved tab.

**Build first:** This is the first user-scoped CA feature.  
**Do not build yet:** Folders, sharing, social.

---

## 4. Tracking whether a user has read an article

**Problem:** Feed feels endless; no completion.

**How:** `user_article_reads (user_id, item_id, read_at)` on click-through (optimistic) or explicit “Mark read”. Privacy: don’t pixel-track external sites.

**Frontend:** Read/unread styling; filter unread.

**Build first:** After saves, or together as one `user_article_state` table (`saved`, `read_at`).  
**Do not build yet:** Time-on-page tracking on third-party sites.

---

## 5. Creating notes / summaries

**Problem:** Headlines are not revision notes.

**How (no LLM first):** Student-authored note `user_ca_notes (user_id, item_id, body)`. Optional later: batch LLM summary into `item.summary` **editorially reviewed**.

**Build first:** User notes.  
**Do not build yet:** Auto-summary of every RSS item (cost + hallucination).

---

## 6. Generating quizzes from saved articles

**Problem:** Reading without retrieval practice.

**How:** Only for **saved** items. Pipeline: (optional) fetch publicly allowed excerpt → generate 3–5 MCQs → store as `questions` under a dedicated topic e.g. `GK / Current snapshot` **or** `ca_generated_questions` with `item_id`. Human review queue before `is_active`.

**Build first:** Manual “add 1 MCQ” admin for featured items.  
**Do not build yet:** Unattended generation into the live bank.

---

## 7. Difficult quizzes using LLMs

**Problem:** Prelims needs statement-style difficulty.

**How:** Separate job: input title+official summary+why_exam_relevant → model produces assertion-reason / “how many correct” items → store `source_type=llm_ca`, `needs_review=true`. Never on the student request path (latency/cost).

**DB:** `llm_jobs`, `prompt_version`, `model`, `token_usage`.

**Cost:** Cap items per day; only saved or featured URLs.

**Build first:** Review UI + daily cap.  
**Do not build yet:** Streaming generation inside the practice runner.

---

## 8. Personalized question bank

**Problem:** One global CA quiz ignores what the user read.

**How:** Sample from questions linked to **that user’s** saved/read item_ids. Fallback to global featured.

**Build first:** Link question ↔ `current_affairs_item_id`.  
**Do not build yet:** Cross-user collaborative filtering.

---

## 9. Tracking quiz performance

**Problem:** Need to know if CA practice works.

**How:** Reuse `tests` / `test_attempts` with `test_kind=ca_quiz`. Analytics already aggregates by topic if you file questions under a CA topic.

**Build first:** Dedicated `test_kind` + dashboard filter.  
**Do not build yet:** A second scoring engine.

---

## 10. Avoiding duplicate questions

**Problem:** Same scheme appears daily; models repeat stems.

**How:** Unique index on normalized `question_text` per topic; embedding similarity later; skip ingest if URL exists (already). For LLM: compare against last N generated hashes.

**Build first:** Exact-text unique constraint (seed scripts already skip duplicates in some paths).  
**Do not build yet:** Vector DB unless duplication is proven painful.

---

## 11. Managing costs and API usage

**Problem:** LLM + fetch can blow budget.

**How:** Daily quotas in DB; refuse jobs when cap hit; cache model outputs by URL hash; use cheapest model for drafts.

**Build first:** Quotas before enabling any paid model.  
**Do not build yet:** Multi-model routers.

---

## 12. Handling failures and retries

**Problem:** RSS feeds fail (worker already `continue`s per feed).

**How:** `ingest_runs` table; retry with backoff; alert if inserted=0 two days running. LLM jobs: status `queued|running|failed|needs_review`.

**Build first:** Logging + dead-letter for ingest.  
**Do not build yet:** Distributed workers (Celery) until volume needs it. A cron + one process is enough.

---

## 13. Evaluating quality of AI-generated questions

**Problem:** Wrong keys destroy trust.

**How:** Mandatory reviewer (`is_active` default false). Sample audit: explanation must cite the linked URL. Track “student dispute” later.

**Build first:** Human-in-the-loop flag.  
**Do not build yet:** Auto-publish LLM items.

---

## Suggested sequence

1. Ops: scheduled ingest + basic metrics.  
2. `user_article_state` (save + read).  
3. User notes.  
4. Manual MCQs linked to items.  
5. Only then LLM draft + review queue + caps.

## Must not claim on a resume until built

AI-generated quizzes, personalized CA banks, article body storage, or “news engine at scale”.
