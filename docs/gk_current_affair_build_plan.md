---

name: GK Current Affairs Hub
overview: Add a shared cross-exam `gk` catalogue with a journey-style hub (Rajasthan / India / World / Static GK), plus a separate Current Affairs discovery page with curated sources and article links—without changing existing UPSC/SSC subjects or practice flows.
todos:

- id: seed-gk-catalogue
content: "Add seed_gk_data.py: exam gk + 4 subjects + full topic tree; free unlock in entitlements"
status: completed
- id: gk-journey-page
content: Add /app/gk journey UI + Navbar link; wire notes/practice via existing APIs with exam_code=gk
status: completed
- id: ca-schema-api
content: Add current_affairs_items (+ sources) models, Alembic migration, list/filter API, seed curated URLs
status: completed
- id: ca-discovery-page
content: "Build /app/current-affairs: how-to-read, filters, article cards, sources library, explore-more disclaimer"
status: completed
- id: gk-notes-questions
content: Author gk notes + bilingual questions in batches (~40–60/topic target); Hindi fill via existing scripts
status: in_progress
- id: ca-daily-pipeline-doc
content: Add worker stub + runbook for daily RSS ingest/filter/enrich without scraping full articles
status: pending
isProject: false

---



# Shared GK Journey + Current Affairs Hub



## Decisions locked

- **Shared catalogue** `exam.code = "gk"` so every new exam skips duplicating GK subjects; one hub covers UPSC, RPSC, and future catalogues.
- **Do not disturb** existing UPSC/SSC subjects (including existing “Current Affairs” practice under those exams), notes registries, or practice/mocks flows.
- **Two new student surfaces**: `/app/gk` (static GK journey) and `/app/current-affairs` (discovery + reading guide + article/blog links).
- **Questions stay on current bilingual schema** (`question_text` / `*_hi`, options, explanations) via existing practice APIs.
- **V1 content default**: full syllabus tree + both pages + notes for all topics + bilingual practice banks seeded in batches (**target ~40–60 Qs/topic**, shipped incrementally; first seed batch covers high-weight topics fully).



## Syllabus (union of UPSC GS + RPSC RAS GK)

Map official Prelims GS / Rajasthan GK into the existing hierarchy `exams → subjects → topics`. Static conceptual GS already lives under UPSC subjects (Polity, History…); the shared `gk` catalogue focuses on **fact-dense, cross-exam GK** plus Rajasthan-specific coverage that other catalogues should not own.

### Subjects under `gk`

1. **Rajasthan GK** (RPSC-weighted)
2. **India GK** (national static + polity/economy/geo facts asked as GK)
3. **World GK** (orgs, geography, IR basics, reports)
4. **Static Misc GK** (awards, books, sports, days, firsts — high-frequency prelims trivia)
5. *(Optional later)* **GK Revision Packs** — skip for V1



### Topic tree (seed as `Topic` rows)

**Rajasthan GK**

- Prehistoric & Sources of History; Major Dynasties & Administration; Freedom / Prajamandal / Integration
- Art, Architecture, Forts & Monuments; Folk Arts, Music, Dance, Handicrafts
- Language, Literature & Dialects; Fairs, Festivals, Customs, Folk Deities
- Physiography (Aravalli, Thar, Plateaus); Climate & Rainfall; Rivers, Lakes, Irrigation
- Soils, Vegetation, Biodiversity & Wildlife; Minerals & Industries; Agriculture & Livestock
- Population, Tribes, Urbanization, Tourism
- Political & Administrative System (Governor–CM–Assembly–HC–Secretariat–District)
- Panchayati Raj & ULBs; State Commissions & Bodies
- Economy, Budget, Schemes & Infrastructure; Rajasthan Current Snapshot (links into CA page)

**India GK**

- Constitution at a Glance; Union & State Organs (fact sheets); Constitutional / Non-Constitutional Bodies
- National Symbols, Capitals, States & UTs; Census & Demographics
- Physical India (mountains, rivers, soils, climate zones); Resources, Crops, Industries, Transport
- Freedom Struggle Timeline & Personalities; Art & Culture Quick Facts
- Economy Snapshot (Budget terms, RBI, schemes taxonomy); Science & Space / Defence highlights
- Environment & National Parks / Biospheres / Ramsar (list-based GK)

**World GK**

- Continents, Oceans, Major Landforms; World Climates & Vegetation
- International Orgs (UN, WTO, IMF, WB, WHO, UNESCO, ILO, …) & HQ / reports
- Important Straits, Canals, Borders; Major Rivers & Mountains
- Global Indices & Reports (HDI, GHI, EPI, Ease of Doing Business successors, etc.)
- Contemporary World Hotspots (framework topics; daily news on CA page)

**Static Misc GK**

- Awards & Honours; Books & Authors; Sports; Important Days; Superlatives & Firsts in India

Reasoning/Mental Ability from RAS is **out of scope** for this hub (belongs with aptitude, not GK).

```mermaid
flowchart TB
  subgraph hub [Student hub - no exam switch required]
    GKPage["/app/gk Journey"]
    CAPage["/app/current-affairs"]
  end
  subgraph catalog [exam.code = gk]
    RJ[Rajasthan GK]
    IN[India GK]
    WD[World GK]
    ST[Static Misc GK]
  end
  GKPage --> RJ
  GKPage --> IN
  GKPage --> WD
  GKPage --> ST
  RJ --> NotesQs[TopicNotes + Questions EN/HI]
  IN --> NotesQs
  WD --> NotesQs
  ST --> NotesQs
  CAPage --> Feed[CA items + curated sources]
  CAPage -.->|"practice deep-dives still via"| ExistingCA[Existing UPSC/SSC Current Affairs subjects]
```





## Product / UX



### `/app/gk` — GK Journey

- Independent of `useSelectedExam()` (always loads `exam_code=gk`).
- One composition: progress across four paths (Rajasthan → India → World → Misc), topic checklist, CTA into **notes** then **practice** (reuse existing Notes + Practice runner via subject/topic ids).
- Nav: add **GK** link in `[frontend/src/components/practica/Navbar.tsx](frontend/src/components/practica/Navbar.tsx)` `appLinks`.
- Route in `[frontend/src/App.tsx](frontend/src/App.tsx)`.



### `/app/current-affairs` — discovery page (new; does not replace practice CA)

Purpose: teach **where to look** and **what is exam-relevant**, then open quality articles.

**Page sections (V1)**

1. **How to read CA** — short guide (static syllabus wearing today’s date; map headline → Polity/Economy/Env/etc.).
2. **Relevance filter** — National / International / Economy / S&T / Environment / Schemes / Rajasthan / Awards-Sports.
3. **Today’s picks** — curated cards: headline, 1–2 line “why it matters for exams”, source, outbound URL.
4. **Trusted sources library** — PIB, PRS, The Hindu / IE Explained, Down To Earth, official Rajasthan portals, UN/WHO releases, etc. (outbound links).
5. **Weekly themes / digests** — grouped reading lists.
6. **Persistent disclaimer** (copy on page): students should use these as a starting map, keep reading beyond the list, and cross-link facts back to static GK for better scores.

Creative layout: newspaper-edition feel without dense broadsheet clutter — date masthead, one featured story strip, then topic rails. Motion: masthead date fade, card stagger, source chip hover. No cards-in-hero rule violation: treat featured strip as editorial layout, not a marketing card stack.

### Entitlements

- Treat `gk` as **cross-exam free unlock** for logged-in users (add to free-tier codes / special-case in `[backend/app/core/entitlements.py](backend/app/core/entitlements.py)`) so buying UPSC/SSC is not required to open the hub.
- Do **not** remove Current Affairs from UPSC/SSC catalogues.



## Backend / data



### Seed (new files; mirror existing patterns)

- `[backend/seed_gk_data.py](backend/seed_gk_data.py)` — create `Exam(code="gk", name="General Knowledge", is_live=True)` + subjects/topics above.
- Notes: `backend/scripts/data/exams/gk/notes_*.py` registered like `[backend/scripts/data/notes_registry.py](backend/scripts/data/notes_registry.py)` but **scoped to gk** (extend seed_content to accept exam code, or gk-specific seeder) — **do not rewrite UPSC note maps**.
- Questions: `backend/scripts/data/exams/gk/questions/...` using existing `Question` bilingual columns; tag with `["gk","rajasthan"]` etc.; `source_type="seed"`.
- Hindi: reuse patterns from `[backend/scripts/fill_missing_hindi.py](backend/scripts/fill_missing_hindi.py)` / sync scripts for any gaps.



### Current Affairs feed (minimal new schema — articles only)

New table `current_affairs_items` (does not touch `questions`):

- `id`, `title`, `summary`, `why_exam_relevant`, `url`, `source_name`, `category`, `region` (national|international|rajasthan|world), `published_on`, `is_featured`, `is_active`, `created_at`
- Optional `current_affairs_sources` for the trusted-library section (name, url, blurb, category).

API module `backend/app/modules/current_affairs/` — list/filter endpoints; admin or seed insert for V1.

**V1 content**: seed 15–30 high-quality real article URLs (World + India + Rajasthan exam-relevant) + full sources library so the page is useful immediately.

## Daily Current Affairs pipeline (plan now; automate after V1)

```mermaid
flowchart LR
  RSS[RSS and official feeds] --> Worker[Daily worker cron]
  Worker --> Filter[Exam-relevance filter rules]
  Filter --> Store[(current_affairs_items)]
  Store --> API[GET /current-affairs]
  API --> Page["/app/current-affairs"]
```



1. **Sources**: PIB releases, PRS Blog, major Explained feeds, Down To Earth, Rajasthan Rajpatra / DIPR / major state news — prefer official + explainers over raw wire copy.
2. **Ingest**: scheduled job in `[backend/app/workers](backend/app/workers)` (or script + cron) once daily IST morning.
3. **Filter**: keyword/topic rules aligned to GK subjects (schemes, bodies, environment treaties, IR orgs, Rajasthan projects); drop entertainment noise.
4. **Enrich**: short `summary` + `why_exam_relevant` (template or LLM-assisted later); always keep outbound `url` to original.
5. **Dedupe** by URL; expire or archive items older than ~90–180 days from “Today’s picks” (keep searchable archive).
6. **Human override**: featured flag for weekly editorial picks.
7. **Practice bridge**: optional later — generate 5 MCQs/day into `gk` Current Snapshot topic using existing Question schema; **not** required for V1 page.

Legal note: store metadata + links, not full scraped article bodies.

## Implementation sequence

1. Seed `gk` exam + full topic tree; entitlement unlock.
2. Build `/app/gk` journey UI wired to subjects/topics/notes/practice.
3. Add CA models + API + seed curated items/sources.
4. Build `/app/current-affairs` page (guide + filters + articles + disclaimer).
5. Author notes + bilingual questions in batches (Rajasthan Geography/History and India GK first for density).
6. Document daily CA worker as follow-up (script stub + runbook in README).



## Out of scope (explicit)

- Removing or renaming UPSC/SSC “Current Affairs” subjects.
- Adding GK subjects into every new exam catalogue.
- RAS Reasoning / Mental Ability inside this hub.
- Scraping full article HTML into Postgres.

