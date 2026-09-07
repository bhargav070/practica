# UPSC Practice AI Documentation

This documentation set is the canonical planning reference for building and scaling **UPSC Practice AI**.

## Document Index

1. `01-PRD.md`  
   Product Requirements Document for Phase 1 MVP and future phases.

2. `02-Technical-Design.md`  
   System architecture, stack choices, modules, data model, and AI generation pipeline.

3. `03-API-Spec.md`  
   REST API contract with request/response examples.

4. `04-Business-GTM-Costs.md`  
   Pricing, revenue model, CAC/LTV assumptions, cost projections, GTM, risks, and roadmap.

5. `05-Payment-Gateway.md`  
   Razorpay plan, third-party setup (KYC, keys, webhooks, settlement), API flow, and go-live checklist.

6. `database.md`  
   Database notes for MVP tables including billing.

7. `06-Notes-CDN-Plan.md`  
   Why static notes should use object storage + CDN, Cloudflare R2 setup, cost sketch, and migration steps from DB-backed notes.

8. `07-Current-Affairs-Pipeline.md`  
   Daily CA ingest (RSS metadata + links), filters, and student desk notes.

## How to Use This Pack

- Start with `01-PRD.md` for product decisions.
- Use `02-Technical-Design.md` to start implementation.
- Use `03-API-Spec.md` for backend/frontend contract.
- Use `04-Business-GTM-Costs.md` for founder planning and investor discussions.
- Use `05-Payment-Gateway.md` before production launch to activate Razorpay and bank settlement.
- Use `06-Notes-CDN-Plan.md` before notes traffic scales (or when trimming Postgres load).

## Google Docs Conversion (Recommended)

If you want this in Google Docs:

1. Open Google Drive.
2. Upload the `.md` files from this `docs` folder.
3. Open each file with Google Docs and choose **File -> Save as Google Docs**.
4. Optionally merge all sections into one master doc.

