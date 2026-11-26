from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from app.admin.router import router as admin_router
from app.analytics.router import router as analytics_router
from app.auth.router import router as auth_router
from app.billing.router import router as billing_router
from app.notifications.admin_router import router as recruitment_admin_router
from app.notifications.router import router as recruitment_router
from app.core.config import settings
from app.core.database import Base, engine
from app.core.ops import RequestLogMiddleware, readiness
from app.core.production import assert_production_safe
from app.core.redis_client import redis_client
from app.core.schema_compat import (
    ensure_auth_schema_compat,
    ensure_billing_schema,
    ensure_content_schema_compat,
    ensure_course_lifecycle_schema,
    ensure_canonical_schema,
    ensure_verification_schema,
    ensure_recruitment_schema,
    ensure_target_practice_schema,
    ensure_tests_schema_compat,
)
from app.exams.router import router as exams_router
from app.modules.exams.router import router as modular_exams_router
from app.modules.subjects.router import router as modular_subjects_router
from app.modules.tests.router import router as modular_tests_router
from app.modules.topics.router import router as modular_topics_router
from app.modules.notes.router import router as modular_notes_router
from app.modules.target_practice.router import router as target_practice_router
from app.modules.current_affairs.router import router as current_affairs_router
from app.tests.router import router as tests_router
from app.users.router import router as users_router

assert_production_safe()

if settings.auto_create_tables:
    Base.metadata.create_all(bind=engine)

# Billing schema needed in all envs (checkout_sessions / payment columns).
try:
    ensure_billing_schema(engine)
except Exception:
    pass

if settings.environment != "production":
    ensure_auth_schema_compat(engine)
    ensure_content_schema_compat(engine)
    ensure_course_lifecycle_schema(engine)
    ensure_canonical_schema(engine)
    ensure_verification_schema(engine)
    ensure_recruitment_schema(engine)
    ensure_tests_schema_compat(engine)
    ensure_target_practice_schema(engine)
    from app.core.schema_compat import ensure_current_affairs_schema

    ensure_current_affairs_schema(engine)
    try:
        from app.content_pipeline.schema import ensure_pipeline_schema

        ensure_pipeline_schema(engine)
    except Exception:
        pass
    try:
        from app.auth.service import ensure_demo_account, ensure_test_full_access_account
        from app.core.database import SessionLocal

        _db = SessionLocal()
        try:
            ensure_demo_account(_db)
            ensure_test_full_access_account(_db)
        finally:
            _db.close()
    except Exception:
        pass


class PracticaSecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        if request.url.path.startswith("/api/v"):
            response.headers.setdefault("X-Frame-Options", "DENY")
            response.headers.setdefault("X-Content-Type-Options", "nosniff")
            response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
            response.headers.setdefault("Permissions-Policy", "fullscreen=(self), geolocation=()")
            response.headers.setdefault("Cache-Control", "no-store")
        return response


app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    docs_url=None if settings.is_production else "/docs",
    redoc_url=None if settings.is_production else "/redoc",
    openapi_url=None if settings.is_production else "/openapi.json",
)

# Request log is innermost, then security headers. CORS stays outermost so preflight is handled first.
app.add_middleware(RequestLogMiddleware)
app.add_middleware(PracticaSecurityHeadersMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_origin_regex=settings.cors_origin_regex_effective,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept", "X-Admin-Key", "X-Razorpay-Signature"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def health_db():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ok", "database": "reachable"}
    except OperationalError:
        return JSONResponse(
            status_code=503,
            content={
                "status": "degraded",
                "database": "unreachable",
                "detail": "Database is not reachable. Start PostgreSQL and verify DATABASE_URL.",
            },
        )


@app.get("/health/ready")
def health_ready():
    code, body = readiness()
    if code == 200:
        return body
    return JSONResponse(status_code=code, content=body)


@app.get("/health/redis")
def health_redis():
    client = redis_client(ping=True)
    if client is None:
        if settings.otp_require_redis:
            return JSONResponse(
                status_code=503,
                content={"status": "degraded", "redis": "unreachable"},
            )
        return {"status": "degraded", "redis": "unreachable", "otp_fallback": "memory"}
    return {"status": "ok", "redis": "reachable"}


@app.exception_handler(OperationalError)
async def database_unavailable_handler(_request: Request, _exc: OperationalError):
    return JSONResponse(
        status_code=503,
        content={
            "detail": "Database is unavailable. Ensure PostgreSQL is running and DATABASE_URL is correct.",
        },
    )


app.include_router(auth_router, prefix=settings.api_v1_prefix)
app.include_router(users_router, prefix=settings.api_v1_prefix)
app.include_router(modular_exams_router, prefix=settings.api_v1_prefix)
app.include_router(modular_subjects_router, prefix=settings.api_v1_prefix)
app.include_router(modular_topics_router, prefix=settings.api_v1_prefix)
app.include_router(modular_notes_router, prefix=settings.api_v1_prefix)
app.include_router(modular_tests_router, prefix=settings.api_v1_prefix)
app.include_router(target_practice_router, prefix=settings.api_v1_prefix)
app.include_router(current_affairs_router, prefix=settings.api_v1_prefix)
app.include_router(exams_router, prefix=settings.api_v1_prefix)
app.include_router(tests_router, prefix=settings.api_v1_prefix)
app.include_router(analytics_router, prefix=settings.api_v1_prefix)
app.include_router(admin_router, prefix=settings.api_v1_prefix)
app.include_router(billing_router, prefix=settings.api_v1_prefix)
app.include_router(recruitment_router, prefix=settings.api_v1_prefix)
app.include_router(recruitment_admin_router, prefix=settings.api_v1_prefix)