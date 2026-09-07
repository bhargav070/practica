# Practica Payment Gateway — Plan, Setup & Operations

**Primary gateway: [Razorpay](https://razorpay.com)** (India)  
**Currency:** INR · amounts stored in **paise** (₹1 = 100 paise)  
**Settlement:** automatic payouts to your linked Indian current/savings account

This doc covers why Razorpay, what you must configure on Razorpay’s side, how money reaches your bank, and how our backend uses Orders + Checkout + Webhooks so entitlements are granted only after a real capture.

---

## 1. Recommendation (why one solid gateway)

| Option | Fit for Practica | Notes |
|--------|------------------|--------|
| **Razorpay (chosen)** | Best | UPI-first (students), cards, netbanking, wallets; settles to your Indian bank; high volume; already named in product blueprint |
| Cashfree | Strong alternative | Similar India rails; use only if commercial terms are better |
| PayU / PhonePe PG | Viable | More ops overhead; no clear advantage for our SKUs |
| Stripe | Poor primary | Weak UPI; not the default for INR consumer edtech |

**We run one production provider (Razorpay).** Local/dev can use `PAYMENT_PROVIDER=mock` so engineers never need live keys. Do **not** collect raw card/UPI on our servers in production — that would require PCI DSS. Razorpay Checkout handles instruments; we only create orders and verify signatures/webhooks.

---

## 2. Product pricing (server source of truth)

| SKU | Price | Entitlement |
|-----|-------|-------------|
| `free` | ₹0 | Limited peek on free-tier catalogues (2 subjects, top 3 chapters, 1 mock). Notes open. Missions: create only. |
| `exam_single` (Paid) | ₹500 (`50000` paise) | One exam catalogue (`exam_code` required). Stackable — buy multiple courses. |
| `exam_all` (Premium) | ₹1500 (`150000` paise) | All catalogues (`premium_all_exams`) |

Amounts are configured in backend env (`SKU_EXAM_SINGLE_PAISE`, `SKU_EXAM_ALL_PAISE`). The client never dictates the charge amount.

---

## 3. End-to-end payment flow (no money mistakes)

```mermaid
sequenceDiagram
  participant Student
  participant SPA as Frontend
  participant API as Practica API
  participant Rzp as Razorpay
  participant Bank as Your bank account

  Student->>SPA: Choose plan + details
  SPA->>API: POST /billing/checkout/create
  API->>API: Persist CheckoutSession (pending)
  API->>Rzp: Create Order (amount from SKU)
  Rzp-->>API: order_id
  API-->>SPA: order_id + key_id + checkout_id
  SPA->>Rzp: Razorpay Checkout (UPI/card/…)
  Student->>Rzp: Pay
  Rzp-->>SPA: payment_id + signature
  SPA->>API: POST /billing/checkout/verify
  API->>API: HMAC verify + fulfill (user + entitlements)
  API-->>SPA: Tokens / subscription state
  Rzp->>API: Webhook payment.captured (backup)
  API->>API: Idempotent fulfill if needed
  Rzp->>Bank: Settlement (T+N per your plan)
```

**Correctness rules we enforce**

1. Order amount is created server-side from SKU — never from the browser.
2. Access is granted only after **signature verification** and/or a verified **webhook** (`payment.captured`).
3. Fulfillment is **idempotent** on `provider_payment_id` / checkout session — double webhooks or double verify cannot double-charge entitlements or create duplicate users.
4. Card/UPI credentials never touch Practica servers in production.

---

## 4. What you must do at Razorpay (third-party checklist)

### 4.1 Business & KYC (required before live money)

1. Create account at [https://dashboard.razorpay.com](https://dashboard.razorpay.com).
2. Complete **KYC / business activation** (PAN, GST if applicable, bank proof, authorised signatory).
3. Add **settlement bank account** (Indian current/savings in the business name). Confirm account under **Bank Accounts / Settlements**.
4. Wait for activation (test mode works immediately; live needs approval).

### 4.2 API keys

| Environment | Where | Env vars |
|-------------|-------|----------|
| Test | Dashboard → **Settings → API Keys → Generate Test Key** | `RAZORPAY_KEY_ID=rzp_test_…` · `RAZORPAY_KEY_SECRET=…` |
| Live | Same page → **Live** (after activation) | `RAZORPAY_KEY_ID=rzp_live_…` · `RAZORPAY_KEY_SECRET=…` |

Never commit secrets. Put them only in server env / secret manager.

### 4.3 Webhooks (required for scale & reliability)

1. Dashboard → **Developers → Webhooks → Add New Webhook**.
2. URL (production): `https://<your-api-host>/api/v1/billing/webhooks/razorpay`
3. Secret: generate and set `RAZORPAY_WEBHOOK_SECRET=…`
4. Enable at least:
   - `payment.captured`
   - `payment.failed` (optional logging)
   - `order.paid` (optional redundancy)
5. Ensure your API is reachable over HTTPS with a valid certificate.

### 4.4 Checkout / payment methods

Under **Settings → Payment Methods**, enable what students use most:

- **UPI** (Intent + Collect) — primary for India students  
- Cards (debit/credit)  
- Netbanking (optional)  
- Wallets (optional)

Disable methods you do not want to support.

### 4.5 Settlement & money in your account

- Razorpay settles captured payments to your linked bank on the **settlement cycle** in your agreement (commonly T+2 / T+3 business days; Instant Settlement is a paid add-on).
- Dashboard → **Reports → Settlements** shows payouts; bank statement will show Razorpay as remitter.
- Fees (MDR + GST) are deducted by Razorpay; net amount is what hits your account.
- Refunds (if you enable them later) reverse to the student and adjust settlement.

### 4.6 Branding & compliance

- Set business name / logo shown on Checkout (Dashboard branding).
- Keep Terms / Refund / Privacy pages on the website (Razorpay / banks may ask during KYC).
- For education SaaS one-time catalogue unlocks we use **Orders + one-time payments** (not Razorpay Subscriptions) unless you later sell recurring monthly plans.

### 4.7 Frontend domain

- Add production frontend origin if Razorpay asks for allowed domains.
- CORS on our API must allow the SPA origin (`CORS_ORIGINS`).

---

## 5. Backend environment variables

```bash
# mock | razorpay | auto  (auto = razorpay when keys set, else mock)
PAYMENT_PROVIDER=auto

RAZORPAY_KEY_ID=rzp_test_xxxxxxxx
RAZORPAY_KEY_SECRET=xxxxxxxx
RAZORPAY_WEBHOOK_SECRET=xxxxxxxx

# Optional overrides (defaults: 50000 / 150000)
SKU_EXAM_SINGLE_PAISE=50000
SKU_EXAM_ALL_PAISE=150000

ENVIRONMENT=production   # disables mock purchase shortcuts
```

Frontend only needs the public key **via the create-checkout API response** (`key_id`). Do not put the secret in Vite env.

---

## 6. API surface (implemented)

| Method | Path | Auth | Purpose |
|--------|------|------|---------|
| GET | `/billing/plans` | public | List SKUs |
| GET | `/billing/subscription` | user | Current entitlements |
| POST | `/billing/checkout/create` | public (signup) / user (purchase) | Create session + Razorpay order |
| POST | `/billing/checkout/verify` | public | Verify signature → fulfill → tokens or subscription |
| POST | `/billing/webhooks/razorpay` | Razorpay signature | Idempotent fulfill on `payment.captured` |
| POST | `/billing/purchase/mock` | user | Dev-only mock grant (blocked in production) |
| POST | `/auth/signup-paid` | public | Legacy mock card/UPI signup (non-production / mock provider only) |

---

## 7. Test mode (before go-live)

1. Set test keys + `PAYMENT_PROVIDER=razorpay` (or `auto`).
2. Use Razorpay test instruments from their docs, e.g.:
   - Success UPI / test cards listed in Razorpay test docs
3. Complete signup → confirm `payments` row `status=captured` and entitlements unlocked.
4. Replay webhook from Dashboard → confirm idempotent (no duplicate user).
5. Switch to **live** keys only after KYC + bank verification.

**Local without Razorpay:** `PAYMENT_PROVIDER=mock` — create/verify still work; money is simulated.

---

## 8. Go-live checklist

- [ ] KYC approved; settlement account verified  
- [ ] Live API keys in production secrets  
- [ ] Webhook URL live + secret set; `payment.captured` enabled  
- [ ] `ENVIRONMENT=production` and mock routes disabled  
- [ ] UPI + cards enabled in Razorpay  
- [ ] One real ₹1–small test (or first SKU) and confirm bank settlement appears  
- [ ] Monitor Dashboard → Payments for failed/captured ratio  
- [ ] Ops alert on webhook 4xx/5xx  

---

## 9. Failure modes we handle

| Event | Behaviour |
|-------|-----------|
| Student pays, browser dies before verify | Webhook fulfills session (creates user / grants plan) |
| Double verify / double webhook | Idempotent; same payment id ignored after fulfill |
| Wrong amount / tampered client | Order amount from server; signature must match order |
| Payment failed | Session stays unfulfilled; no entitlements |
| Live keys missing in production | Checkout create returns 503 with clear error |

---

## 10. Scaling notes

- Razorpay Orders + Checkout scales to large concurrent student traffic; our API only does cheap HMAC + DB upserts.
- Keep webhook handler fast (verify → fulfill → 200). Heavy email can be async later.
- Unique index on `provider_payment_id` prevents duplicate ledger rows.
- For multi-lakh users, add monitoring on `checkout_sessions` stuck in `paid` / not `fulfilled`.

---

## 11. Future (optional)

- Invoices / GST e-invoice for B2B  
- Partial refunds admin API  
- Razorpay Payment Links for WhatsApp sales  
- International cards via Razorpay International (if needed later)

Until those are needed, **Razorpay one-time Orders** is the solid path for catalogue unlocks.
