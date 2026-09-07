# My contributions (interview notebook — not a resume)

This file is a **worksheet**. The repository does not record who wrote each line. Frontend includes Lovable/shadcn scaffolding (`lovable-tagger`). Treat authorship as **mixed** (you + tools + earlier templates) unless you remember a specific decision.

Fill in the blanks in first person before interviews. Do not copy this file onto a resume.

---

## What I personally decided

*(Examples to confirm or delete.)*

- [ ] Product name Practica vs older “UPSC Practice AI” branding  
- [ ] Shared `exam.code = gk` instead of GK subjects on every catalogue  
- [ ] Current affairs as **links + metadata**, not scraped bodies  
- [ ] Free tier = first 2 subjects / 3 chapters / 1 mock  
- [ ] SKU prices ₹500 / ₹1500  
- [ ] JSON `question_ids` on `tests`  
- [ ] Tokens in localStorage vs cookies  
- [ ] Other: _________________________________

If you did **not** make a decision, say: “That was already in the codebase; I can explain how it works.”

---

## What I personally configured

- [ ] Local Postgres / Docker Compose  
- [ ] `.env` JWT, CORS, `VITE_API_URL`  
- [ ] Razorpay test keys (if any)  
- [ ] Google OAuth client + redirect `.../login/google/callback`  
- [ ] Email provider (console vs SMTP vs Resend)  
- [ ] Seed commands (`seed.py`, `seed_ssc_cgl.py`, `seed_gk.py`)  
- [ ] Other: _________________________________

---

## What I personally integrated

- [ ] SPA ↔ FastAPI Axios/JWT  
- [ ] Razorpay Checkout (`frontend/src/lib/razorpay.ts` + billing APIs)  
- [ ] Google OAuth code exchange  
- [ ] RSS ingest worker  
- [ ] Hindi generate/sync scripts  
- [ ] Other: _________________________________

---

## What I personally tested

Be specific (flows, not “tested the app”).

- [ ] Signup OTP (console debug_otp) → login → `/app`  
- [ ] Practice create → timer → submit → results reload  
- [ ] Refresh mid-test (expect: answers/timer lost — document as known issue)  
- [ ] Free user 402 on locked chapter / second mock  
- [ ] GK page with `exam_code=gk`  
- [ ] CA page + external link  
- [ ] Mock checkout vs Razorpay sandbox  
- [ ] Seed wipe impact on old attempts  
- [ ] Other: _________________________________

Automated tests today do **not** cover these; if you only clicked through, say “manual QA.”

---

## What I personally debugged

- [ ] CORS localhost vs 127.0.0.1  
- [ ] Token refresh 401 loop  
- [ ] Entitlement 402 on GK or UPSC  
- [ ] Reseed breaking results (missing question UUIDs)  
- [ ] Redis down → in-memory OTP  
- [ ] Other: _________________________________

---

## What I understand (self-check)

Explain each out loud without the file open:

1. Access vs refresh JWT and rotation  
2. How `get_current_user` maps `sub` to `users.id`  
3. How `generate_test` picks unseen questions  
4. How `submit_test` computes score and weak topics  
5. How `progress_pct` is defined  
6. Why `gk` is full-free in `SHARED_FREE_FULL_ACCESS_CODES`  
7. What CA ingest writes vs does not write  
8. Mock vs Razorpay checkout path  
9. Why admin question routes are dangerous  
10. Difference between this repo and the old Next.js README

Mark unknown items below.

---

## What I still need to learn

- [ ] PostgreSQL `EXPLAIN` on the unseen-question query  
- [ ] Razorpay webhook idempotency in `fulfillment.py` line by line  
- [ ] Alembic vs `schema_compat.create_all`  
- [ ] XSS vs HttpOnly cookies  
- [ ] How I would add a unique constraint on one attempt per test  
- [ ] OAuth authorization-code details in `oauth_google.py`  
- [ ] Other: _________________________________

---

## What I plan to implement myself next

Pick from `11-development-roadmap.md`. Suggested first personal wins:

1. Protect or remove `/admin` routes  
2. Pytest for submit scoring + one entitlement case  
3. SPA logout → `POST /auth/logout`  
4. Unique submit / in-progress persistence  
5. User save/read for current affairs (if that’s your product bet)

Write a date and a definition of done:

| Next item | Done when | Date |
| --------- | --------- | ---- |
| | | |

---

## Honest attribution sentence (for interviews)

“Practica is a full-stack exam-prep MVP. I can walk through the FastAPI domain model, auth, scoring, and entitlements in this repo. Parts of the UI were generated/scaffolded. I don’t claim I independently authored every file. The improvements I’m doing next are ___.”
