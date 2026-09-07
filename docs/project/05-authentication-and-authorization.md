# Authentication and Authorization

Implementation lives in `backend/app/auth/`, `backend/app/core/security.py`, `backend/app/core/deps.py`, `backend/app/core/entitlements.py`, and `frontend/src/context/auth-context.tsx`.

## Registration (email)

```
User enters name, email, password
  → POST /api/v1/auth/otp/send  { email, purpose: "signup" }
  → If email already in users → 409
  → 6-digit OTP hashed (sha256 with JWT secret) stored in Redis SETEX (TTL 600s)
     or in-process dict if Redis ping fails
  → Email via console (logs OTP), SMTP, or Resend
  → POST /api/v1/auth/otp/verify  { email, otp, purpose }
  → OTP compared, key deleted (single use)
  → JWT type=email_verify, sub=email, TTL 30 minutes
  → POST /api/v1/auth/signup  { email, full_name, password, email_verification_token }
  → Token must match email
  → password hashed (pbkdf2_sha256 preferred; bcrypt still verified)
  → User row; premium_all_exams=false (free)
  → Access + refresh JWTs; refresh persisted in refresh_tokens
  → Frontend persistTokens → localStorage
```

Paid signup uses `POST /billing/checkout/create` with `purpose=signup` after OTP, then Razorpay or mock confirm + verify (issues tokens on fulfillment). Legacy `POST /auth/signup-paid` is disabled when provider is Razorpay or `ENVIRONMENT=production`.

## Login (email/password)

```
POST /auth/login { email, password }
  → Load active user by email
  → verify_password against password_hash
  → Fail if Google-only (no hash) or mismatch → 401
  → Issue access + refresh; store refresh row
  → SPA setTokens + navigate to /app or previous from
```

## Google OAuth (if configured)

```
GET /auth/google/url?redirect_uri=<SPA origin>/login/google/callback
  → redirect_uri allowlisted
  → Browser to Google
  → POST /auth/google/exchange { code, redirect_uri }
  → Token exchange + profile
  → Find or create user (oauth_provider/subject); skip OTP
  → Issue JWT pair
```

Without `GOOGLE_OAUTH_CLIENT_ID/SECRET`, the UI shows an error toast.

## Password handling

- Hash: passlib `CryptContext(schemes=["pbkdf2_sha256", "bcrypt"], deprecated="auto")`.
- New hashes use pbkdf2_sha256 (comment in code: local bcrypt backend issues).
- Minimum password length 8 on signup schemas.
- Checkout sessions store **hashed** password until fulfillment for paid signup.

## Session / tokens

| Token | Lifetime (config defaults) | Storage |
| ----- | -------------------------- | ------- |
| Access JWT | 1440 minutes (24h) | localStorage + Axios header |
| Refresh JWT | 30 days | localStorage + `refresh_tokens.token` |
| Email verify JWT | 30 minutes | Memory until signup |

JWT claims: `sub`, `type` (`access` \| `refresh` \| `email_verify`), `iat`, `exp`, `jti`. Signed HS256 with `JWT_SECRET_KEY`.

Access tokens are **not** stored server-side. Refresh tokens **are** (for revoke/rotate).

### Refresh

```
POST /auth/refresh { refresh_token }
  → Row must exist, not revoked, not expired
  → User must be active
  → Old refresh is_revoked=true
  → New pair issued
```

Axios interceptor: on 401, one retry after refresh.

### Logout (as implemented)

- **API:** `POST /auth/logout` `{ refresh_token }` sets `is_revoked` if found; always `{ success: true }`.
- **SPA:** `logout()` in `auth-context.tsx` clears user + tokens in localStorage. **It does not call `/auth/logout`.** Refresh tokens remain valid until expiry unless something else revokes them.

## Authentication middleware

`HTTPBearer` FastAPI dependency `get_current_user`:

- Decode JWT, require `type==access` and `sub`.
- Load `User` where `id == sub` and `is_active`.
- Else 401 `Invalid or expired token`.

`get_current_user_optional` used for `/exams` listing and purchase checkout create.

## Protected routes

**Frontend:** any `/app/*` requires `accessToken` after hydration; else redirect `/login`.

**Backend (typical):** exams list optional; most content/analytics/CA/notes/tests/me require Bearer.

**Unauthenticated:**

- `GET /health`, `GET /health/db`
- Auth OTP/login/signup/Google URL
- `GET /billing/plans`, `GET /billing/provider`
- `GET /tests/mocks` (mock catalogue is **code**, not DB, and **not** auth-gated)
- `GET /legacy/*` catalogue reads
- `POST /admin/questions/*` (**no auth**)
- Razorpay webhook (signature, not user JWT)

## Authorization (entitlements)

Not RBAC. Rules in `entitlements.py`:

| Tier | How | Practice | Mocks | Missions | Notes | GK (`code=gk`) |
| ---- | --- | -------- | ----- | -------- | ----- | -------------- |
| Free | Default signup | First 2 subjects, first 3 chapters on free-tier codes (`upsc`, `gk` in config). Locked catalogues 402. | 1 mock per exam | Create plan only | All authenticated | **Full** via `SHARED_FREE_FULL_ACCESS_CODES` |
| Paid | `user_exam_entitlements` row | Full on entitled exam | Unlimited on entitled | Sets allowed | All | Full |
| Premium | `premium_all_exams` | All catalogues | Unlimited | Allowed | All | Full |

HTTP 402 with payment copy when generating tests on locked content.

`DEV_BYPASS_ENTITLEMENTS` skips checks (dev only).

Demo account (non-production startup): `demo@practica.app` / `Demo@12345`, `premium_all_exams=true`.

## Complete login request flow (email)

```
User submits login
  → SPA POST /api/v1/auth/login
  → Backend validates credentials + password_hash
  → Backend creates access JWT + refresh JWT + refresh_tokens row
  → SPA stores tokens in localStorage, sets Authorization
  → SPA GET /me
  → Protected pages send Bearer on every Axios call
  → 401 → POST /auth/refresh → retry
```

## Security considerations (implemented vs improve)

**Implemented**

- Password hashing.
- OTP hashed at rest; single-use; TTL.
- Refresh rotation.
- CORS allowlist + localhost regex.
- API security headers on `/api/v*`.
- Redirect URI check for Google.
- Content-protection UI (context menu deterrence) — not real DRM.
- Checkout password stored hashed.

**Should improve**

- JWT in localStorage (XSS can steal tokens). HttpOnly cookies are stronger.
- 24h access token is long.
- Frontend logout does not revoke refresh.
- Admin question APIs have no authentication (anyone who can hit the API can insert questions).
- Default `JWT_SECRET_KEY=change_me_in_production`.
- Demo credentials in source/config.
- `GET /legacy/*` and `GET /tests/mocks` leak/unauthenticated surfaces.
- No rate limit on login/OTP (OTP can be emailed; console provider returns `debug_otp` in JSON).
- Refresh token stored as full JWT string (revocation works, but DB leak = session leak).
- No CSRF strategy (Bearer header reduces classic CSRF; cookies would need CSRF).
- Duplicate test submit allowed (no idempotency on attempt).
