from sqlalchemy import inspect, text
from sqlalchemy.engine import Engine


def _has_index(inspector, table_name: str, index_name: str) -> bool:
    return any(idx.get("name") == index_name for idx in inspector.get_indexes(table_name))


def ensure_auth_schema_compat(engine: Engine) -> None:
    """
    Dev-safe compatibility patch for databases created before OAuth/entitlement fields existed.
    Idempotent and only adds missing structures.
    """
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "users" not in tables:
        return

    user_columns = {col["name"] for col in inspector.get_columns("users")}
    statements: list[str] = []

    if "oauth_provider" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN oauth_provider VARCHAR(32)")
    if "oauth_subject" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN oauth_subject VARCHAR(255)")
    if "premium_all_exams" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN premium_all_exams BOOLEAN NOT NULL DEFAULT FALSE")
    if "streak_last_date" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN streak_last_date DATE")
    if "avatar_url" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN avatar_url TEXT")
    if "bio" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN bio TEXT NOT NULL DEFAULT ''")
    if "headline" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN headline VARCHAR(255) NOT NULL DEFAULT ''")
    if "education" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN education JSON NOT NULL DEFAULT '[]'")
    if "experience" not in user_columns:
        statements.append("ALTER TABLE users ADD COLUMN experience JSON NOT NULL DEFAULT '[]'")

    if statements:
        with engine.begin() as conn:
            for stmt in statements:
                conn.execute(text(stmt))

    # Refresh inspector view after potential column additions.
    inspector = inspect(engine)
    if not _has_index(inspector, "users", "ix_users_oauth_provider"):
        with engine.begin() as conn:
            conn.execute(text("CREATE INDEX ix_users_oauth_provider ON users (oauth_provider)"))
    if not _has_index(inspector, "users", "ix_users_oauth_subject"):
        with engine.begin() as conn:
            conn.execute(text("CREATE INDEX ix_users_oauth_subject ON users (oauth_subject)"))

    tables = set(inspector.get_table_names())
    if "user_exam_entitlements" not in tables:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE user_exam_entitlements (
                        id UUID NOT NULL PRIMARY KEY,
                        user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                        exam_id UUID NOT NULL REFERENCES exams(id) ON DELETE CASCADE,
                        created_at TIMESTAMPTZ NOT NULL,
                        CONSTRAINT uq_user_exam_entitlement UNIQUE (user_id, exam_id)
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_user_exam_entitlements_user_id ON user_exam_entitlements (user_id)"))
            conn.execute(text("CREATE INDEX ix_user_exam_entitlements_exam_id ON user_exam_entitlements (exam_id)"))


def ensure_content_schema_compat(engine: Engine) -> None:
    """Add topic_notes table and bilingual question columns when missing."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())

    if "topic_notes" not in tables and "topics" in tables:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE topic_notes (
                        id UUID NOT NULL PRIMARY KEY,
                        topic_id UUID NOT NULL UNIQUE REFERENCES topics(id) ON DELETE CASCADE,
                        title VARCHAR(255) NOT NULL,
                        summary TEXT NOT NULL DEFAULT '',
                        content_blocks JSON NOT NULL DEFAULT '[]',
                        reading_time_min INTEGER NOT NULL DEFAULT 5,
                        updated_at TIMESTAMPTZ NOT NULL
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_topic_notes_topic_id ON topic_notes (topic_id)"))

    if "questions" in tables:
        q_cols = {col["name"] for col in inspector.get_columns("questions")}
        hi_cols = [
            "question_text_hi",
            "option_a_hi",
            "option_b_hi",
            "option_c_hi",
            "option_d_hi",
            "explanation_hi",
        ]
        statements = [f"ALTER TABLE questions ADD COLUMN {c} TEXT NOT NULL DEFAULT ''" for c in hi_cols if c not in q_cols]
        if statements:
            with engine.begin() as conn:
                for stmt in statements:
                    conn.execute(text(stmt))


def ensure_tests_schema_compat(engine: Engine) -> None:
    """Add mock/practice metadata columns on tests when missing."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "tests" not in tables:
        return

    columns = {col["name"] for col in inspector.get_columns("tests")}
    statements: list[str] = []
    if "test_kind" not in columns:
        statements.append("ALTER TABLE tests ADD COLUMN test_kind VARCHAR(32) NOT NULL DEFAULT 'practice'")
    if "mock_template_id" not in columns:
        statements.append("ALTER TABLE tests ADD COLUMN mock_template_id VARCHAR(64)")

    if statements:
        with engine.begin() as conn:
            for stmt in statements:
                conn.execute(text(stmt))

    inspector = inspect(engine)
    if not _has_index(inspector, "tests", "ix_tests_test_kind"):
        with engine.begin() as conn:
            conn.execute(text("CREATE INDEX ix_tests_test_kind ON tests (test_kind)"))


def ensure_billing_schema(engine: Engine) -> None:
    """Checkout sessions + extended payment columns for Razorpay."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())

    if "checkout_sessions" not in tables and "users" in tables:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE checkout_sessions (
                        id UUID NOT NULL PRIMARY KEY,
                        purpose VARCHAR(32) NOT NULL DEFAULT 'signup',
                        status VARCHAR(32) NOT NULL DEFAULT 'created',
                        email VARCHAR(255),
                        full_name VARCHAR(255),
                        password_hash VARCHAR(255),
                        user_id UUID REFERENCES users(id) ON DELETE SET NULL,
                        sku VARCHAR(32) NOT NULL,
                        exam_code VARCHAR(64),
                        amount_paise INTEGER NOT NULL,
                        currency VARCHAR(8) NOT NULL DEFAULT 'INR',
                        provider VARCHAR(32) NOT NULL DEFAULT 'razorpay',
                        provider_order_id VARCHAR(128) NOT NULL DEFAULT '',
                        provider_payment_id VARCHAR(128) NOT NULL DEFAULT '',
                        meta JSON NOT NULL DEFAULT '{}',
                        expires_at TIMESTAMPTZ,
                        fulfilled_at TIMESTAMPTZ,
                        created_at TIMESTAMPTZ NOT NULL
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_checkout_sessions_purpose ON checkout_sessions (purpose)"))
            conn.execute(text("CREATE INDEX ix_checkout_sessions_status ON checkout_sessions (status)"))
            conn.execute(text("CREATE INDEX ix_checkout_sessions_email ON checkout_sessions (email)"))
            conn.execute(text("CREATE INDEX ix_checkout_sessions_user_id ON checkout_sessions (user_id)"))
            conn.execute(text("CREATE INDEX ix_checkout_sessions_provider ON checkout_sessions (provider)"))
            conn.execute(
                text("CREATE INDEX ix_checkout_sessions_provider_order_id ON checkout_sessions (provider_order_id)")
            )
            conn.execute(
                text(
                    "CREATE INDEX ix_checkout_sessions_provider_payment_id ON checkout_sessions (provider_payment_id)"
                )
            )
            conn.execute(text("CREATE INDEX ix_checkout_sessions_created_at ON checkout_sessions (created_at)"))

    if "payments" not in tables:
        return

    inspector = inspect(engine)
    cols = {col["name"] for col in inspector.get_columns("payments")}
    statements: list[str] = []
    if "checkout_session_id" not in cols:
        statements.append(
            "ALTER TABLE payments ADD COLUMN checkout_session_id UUID "
            "REFERENCES checkout_sessions(id) ON DELETE SET NULL"
        )
    if "currency" not in cols:
        statements.append("ALTER TABLE payments ADD COLUMN currency VARCHAR(8) NOT NULL DEFAULT 'INR'")
    if "sku" not in cols:
        statements.append("ALTER TABLE payments ADD COLUMN sku VARCHAR(32) NOT NULL DEFAULT ''")
    if "exam_code" not in cols:
        statements.append("ALTER TABLE payments ADD COLUMN exam_code VARCHAR(64)")
    if "status" not in cols:
        statements.append("ALTER TABLE payments ADD COLUMN status VARCHAR(32) NOT NULL DEFAULT 'captured'")
    if "method" not in cols:
        statements.append("ALTER TABLE payments ADD COLUMN method VARCHAR(32) NOT NULL DEFAULT ''")
    if "provider_order_id" not in cols:
        statements.append("ALTER TABLE payments ADD COLUMN provider_order_id VARCHAR(128) NOT NULL DEFAULT ''")

    if statements:
        with engine.begin() as conn:
            for stmt in statements:
                conn.execute(text(stmt))

    inspector = inspect(engine)
    if "payments" in inspector.get_table_names():
        if not _has_index(inspector, "payments", "ix_payments_checkout_session_id"):
            with engine.begin() as conn:
                conn.execute(text("CREATE INDEX ix_payments_checkout_session_id ON payments (checkout_session_id)"))
        if not _has_index(inspector, "payments", "ix_payments_status"):
            with engine.begin() as conn:
                conn.execute(text("CREATE INDEX ix_payments_status ON payments (status)"))
        if not _has_index(inspector, "payments", "ix_payments_provider_order_id"):
            with engine.begin() as conn:
                conn.execute(text("CREATE INDEX ix_payments_provider_order_id ON payments (provider_order_id)"))
        if not _has_index(inspector, "payments", "ix_payments_provider_payment_id"):
            with engine.begin() as conn:
                conn.execute(text("CREATE INDEX ix_payments_provider_payment_id ON payments (provider_payment_id)"))


def ensure_target_practice_schema(engine: Engine) -> None:
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "users" not in tables or "exams" not in tables:
        return

    if "target_practice_plans" not in tables:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE target_practice_plans (
                        id UUID NOT NULL PRIMARY KEY,
                        user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                        exam_id UUID NOT NULL REFERENCES exams(id) ON DELETE CASCADE,
                        days_left INTEGER NOT NULL,
                        pace VARCHAR(16) NOT NULL DEFAULT 'moderate',
                        plan_name VARCHAR(120) NOT NULL DEFAULT 'Mission Plan',
                        total_sets INTEGER NOT NULL DEFAULT 0,
                        current_set_index INTEGER NOT NULL DEFAULT 0,
                        sets_config JSON NOT NULL DEFAULT '[]',
                        status VARCHAR(32) NOT NULL DEFAULT 'active',
                        created_at TIMESTAMPTZ NOT NULL
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_target_practice_plans_user_id ON target_practice_plans (user_id)"))
            conn.execute(text("CREATE INDEX ix_target_practice_plans_exam_id ON target_practice_plans (exam_id)"))
            conn.execute(text("CREATE INDEX ix_target_practice_plans_status ON target_practice_plans (status)"))
        return

    columns = {col["name"] for col in inspector.get_columns("target_practice_plans")}
    if "plan_name" not in columns:
        with engine.begin() as conn:
            conn.execute(
                text(
                    "ALTER TABLE target_practice_plans "
                    "ADD COLUMN plan_name VARCHAR(120) NOT NULL DEFAULT 'Mission Plan'"
                )
            )


def ensure_current_affairs_schema(engine: Engine) -> None:
    """Create CA feed + sources tables when missing (dev-safe idempotent)."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())

    if "current_affairs_items" not in tables:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE current_affairs_items (
                        id UUID NOT NULL PRIMARY KEY,
                        title VARCHAR(400) NOT NULL,
                        summary TEXT NOT NULL DEFAULT '',
                        why_exam_relevant TEXT NOT NULL DEFAULT '',
                        url TEXT NOT NULL,
                        source_name VARCHAR(160) NOT NULL DEFAULT '',
                        category VARCHAR(64) NOT NULL DEFAULT 'national',
                        region VARCHAR(32) NOT NULL DEFAULT 'national',
                        published_on DATE,
                        is_featured BOOLEAN NOT NULL DEFAULT FALSE,
                        is_active BOOLEAN NOT NULL DEFAULT TRUE,
                        created_at TIMESTAMPTZ NOT NULL,
                        CONSTRAINT uq_current_affairs_items_url UNIQUE (url)
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_current_affairs_items_category ON current_affairs_items (category)"))
            conn.execute(text("CREATE INDEX ix_current_affairs_items_region ON current_affairs_items (region)"))
            conn.execute(text("CREATE INDEX ix_current_affairs_items_published_on ON current_affairs_items (published_on)"))
            conn.execute(text("CREATE INDEX ix_current_affairs_items_is_featured ON current_affairs_items (is_featured)"))
            conn.execute(text("CREATE INDEX ix_current_affairs_items_is_active ON current_affairs_items (is_active)"))

    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "current_affairs_sources" not in tables:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE current_affairs_sources (
                        id UUID NOT NULL PRIMARY KEY,
                        name VARCHAR(160) NOT NULL,
                        url TEXT NOT NULL,
                        blurb TEXT NOT NULL DEFAULT '',
                        category VARCHAR(64) NOT NULL DEFAULT 'general',
                        sort_order INTEGER NOT NULL DEFAULT 0,
                        is_active BOOLEAN NOT NULL DEFAULT TRUE,
                        created_at TIMESTAMPTZ NOT NULL,
                        CONSTRAINT uq_current_affairs_sources_url UNIQUE (url)
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_current_affairs_sources_category ON current_affairs_sources (category)"))
            conn.execute(text("CREATE INDEX ix_current_affairs_sources_is_active ON current_affairs_sources (is_active)"))

