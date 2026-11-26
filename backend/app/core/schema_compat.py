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
    pw_col = next((col for col in inspector.get_columns("users") if col["name"] == "password_hash"), None)
    if pw_col is not None and pw_col.get("nullable") is False:
        statements.append("ALTER TABLE users ALTER COLUMN password_hash DROP NOT NULL")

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


def ensure_course_lifecycle_schema(engine: Engine) -> None:
    """Add course state, question versions, and audit tables on databases created before them."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "exams" not in tables:
        return

    def _cols(table: str) -> set[str]:
        return {col["name"] for col in inspect(engine).get_columns(table)}

    statements: list[str] = []
    exam_cols = _cols("exams")
    added_lifecycle = "lifecycle_state" not in exam_cols
    if added_lifecycle:
        statements.append(
            "ALTER TABLE exams ADD COLUMN lifecycle_state VARCHAR(32) NOT NULL DEFAULT 'published'"
        )
    if "content_version" not in exam_cols:
        statements.append("ALTER TABLE exams ADD COLUMN content_version INTEGER NOT NULL DEFAULT 1")

    if "questions" in tables:
        qcols = _cols("questions")
        if "quality_state" not in qcols:
            statements.append(
                "ALTER TABLE questions ADD COLUMN quality_state VARCHAR(32) NOT NULL DEFAULT 'legacy_approved'"
            )
        if "withdrawn" not in qcols:
            statements.append("ALTER TABLE questions ADD COLUMN withdrawn BOOLEAN NOT NULL DEFAULT FALSE")
        if "version_no" not in qcols:
            statements.append("ALTER TABLE questions ADD COLUMN version_no INTEGER NOT NULL DEFAULT 1")

    if "tests" in tables and "question_version_ids" not in _cols("tests"):
        statements.append("ALTER TABLE tests ADD COLUMN question_version_ids JSON NOT NULL DEFAULT '[]'")

    if statements:
        with engine.begin() as conn:
            for stmt in statements:
                conn.execute(text(stmt))
            if added_lifecycle:
                conn.execute(text("UPDATE exams SET lifecycle_state = 'disabled' WHERE is_live = FALSE"))
                conn.execute(text("UPDATE exams SET lifecycle_state = 'published' WHERE is_live = TRUE"))

    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "question_versions" not in tables:
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE question_versions (
                        id UUID NOT NULL PRIMARY KEY,
                        question_id UUID NOT NULL REFERENCES questions(id) ON DELETE CASCADE,
                        version_no INTEGER NOT NULL,
                        snapshot JSON NOT NULL,
                        created_at TIMESTAMPTZ NOT NULL,
                        CONSTRAINT uq_question_version_no UNIQUE (question_id, version_no)
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_question_versions_question_id ON question_versions (question_id)"))

    if "attempt_answers" in tables and "question_version_id" not in _cols("attempt_answers"):
        with engine.begin() as conn:
            conn.execute(text("ALTER TABLE attempt_answers ADD COLUMN question_version_id UUID"))
            conn.execute(
                text(
                    """
                    ALTER TABLE attempt_answers
                    ADD CONSTRAINT fk_attempt_answers_question_version
                    FOREIGN KEY (question_version_id) REFERENCES question_versions(id) ON DELETE SET NULL
                    """
                )
            )

    if "platform_controls" not in inspect(engine).get_table_names():
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE platform_controls (
                        id INTEGER NOT NULL PRIMARY KEY,
                        content_version INTEGER NOT NULL DEFAULT 1,
                        kill_switch BOOLEAN NOT NULL DEFAULT FALSE,
                        updated_at TIMESTAMPTZ NOT NULL
                    )
                    """
                )
            )

    if "admin_audit_logs" not in inspect(engine).get_table_names():
        with engine.begin() as conn:
            conn.execute(
                text(
                    """
                    CREATE TABLE admin_audit_logs (
                        id UUID NOT NULL PRIMARY KEY,
                        actor VARCHAR(128) NOT NULL,
                        action VARCHAR(64) NOT NULL,
                        entity_type VARCHAR(64) NOT NULL,
                        entity_id VARCHAR(64) NOT NULL DEFAULT '',
                        from_state VARCHAR(32) NOT NULL DEFAULT '',
                        to_state VARCHAR(32) NOT NULL DEFAULT '',
                        detail JSON NOT NULL,
                        created_at TIMESTAMPTZ NOT NULL
                    )
                    """
                )
            )
            conn.execute(text("CREATE INDEX ix_admin_audit_logs_action ON admin_audit_logs (action)"))
            conn.execute(text("CREATE INDEX ix_admin_audit_logs_created_at ON admin_audit_logs (created_at)"))


def ensure_canonical_schema(engine: Engine) -> None:
    """Canonical subject bank. create_all also creates these; this covers older dev databases."""
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "questions" not in tables or "canonical_subjects" in tables:
        return
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                CREATE TABLE canonical_subjects (
                    id UUID PRIMARY KEY,
                    slug VARCHAR(80) NOT NULL UNIQUE,
                    name VARCHAR(160) NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE canonical_topics (
                    id UUID PRIMARY KEY,
                    subject_id UUID NOT NULL REFERENCES canonical_subjects(id) ON DELETE CASCADE,
                    slug VARCHAR(80) NOT NULL,
                    name VARCHAR(160) NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL,
                    CONSTRAINT uq_canonical_topic_slug UNIQUE (subject_id, slug)
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE canonical_subtopics (
                    id UUID PRIMARY KEY,
                    topic_id UUID NOT NULL REFERENCES canonical_topics(id) ON DELETE CASCADE,
                    slug VARCHAR(80) NOT NULL,
                    name VARCHAR(160) NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL,
                    CONSTRAINT uq_canonical_subtopic_slug UNIQUE (topic_id, slug)
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE canonical_aliases (
                    id UUID PRIMARY KEY,
                    alias VARCHAR(160) NOT NULL UNIQUE,
                    subject_id UUID REFERENCES canonical_subjects(id) ON DELETE CASCADE,
                    topic_id UUID REFERENCES canonical_topics(id) ON DELETE CASCADE
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE exam_topic_maps (
                    id UUID PRIMARY KEY,
                    exam_id UUID NOT NULL REFERENCES exams(id) ON DELETE CASCADE,
                    topic_id UUID NOT NULL UNIQUE REFERENCES topics(id) ON DELETE CASCADE,
                    canonical_topic_id UUID NOT NULL REFERENCES canonical_topics(id) ON DELETE CASCADE,
                    created_at TIMESTAMPTZ NOT NULL
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE question_subtopics (
                    id UUID PRIMARY KEY,
                    question_id UUID NOT NULL REFERENCES questions(id) ON DELETE CASCADE,
                    subtopic_id UUID NOT NULL REFERENCES canonical_subtopics(id) ON DELETE CASCADE,
                    CONSTRAINT uq_question_subtopic UNIQUE (question_id, subtopic_id)
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE question_exam_eligibility (
                    id UUID PRIMARY KEY,
                    question_id UUID NOT NULL REFERENCES questions(id) ON DELETE CASCADE,
                    exam_id UUID NOT NULL REFERENCES exams(id) ON DELETE CASCADE,
                    status VARCHAR(16) NOT NULL,
                    difficulty_band VARCHAR(16) NOT NULL DEFAULT '',
                    created_at TIMESTAMPTZ NOT NULL,
                    CONSTRAINT uq_question_exam_eligibility UNIQUE (question_id, exam_id)
                )
                """
            )
        )


def ensure_verification_schema(engine: Engine) -> None:
    inspector = inspect(engine)
    tables = set(inspector.get_table_names())
    if "questions" not in tables or "question_verifications" in tables:
        return
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                CREATE TABLE question_verifications (
                    id UUID PRIMARY KEY,
                    question_id UUID NOT NULL REFERENCES questions(id) ON DELETE CASCADE,
                    structural_status VARCHAR(24) NOT NULL,
                    deterministic_status VARCHAR(24) NOT NULL,
                    independent_status VARCHAR(24) NOT NULL,
                    independent_detail TEXT NOT NULL DEFAULT '',
                    source_status VARCHAR(24) NOT NULL,
                    source_detail TEXT NOT NULL DEFAULT '',
                    code_execution_status VARCHAR(24) NOT NULL,
                    code_detail TEXT NOT NULL DEFAULT '',
                    fatal JSON NOT NULL,
                    created_at TIMESTAMPTZ NOT NULL
                )
                """
            )
        )
        conn.execute(text("CREATE INDEX ix_question_verifications_question_id ON question_verifications (question_id)"))


def ensure_recruitment_schema(engine: Engine) -> None:
    inspector = inspect(engine)
    if "users" not in set(inspector.get_table_names()):
        return
    if "recruitment_sources" in set(inspector.get_table_names()):
        return
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                CREATE TABLE recruitment_sources (
                    id UUID PRIMARY KEY,
                    code VARCHAR(64) NOT NULL UNIQUE,
                    name VARCHAR(160) NOT NULL,
                    category VARCHAR(32) NOT NULL,
                    homepage_url TEXT NOT NULL DEFAULT '',
                    feed_url TEXT NOT NULL DEFAULT '',
                    kind VARCHAR(16) NOT NULL,
                    is_active BOOLEAN NOT NULL DEFAULT TRUE,
                    last_checked_at TIMESTAMPTZ,
                    last_error TEXT NOT NULL DEFAULT '',
                    failure_count INTEGER NOT NULL DEFAULT 0,
                    created_at TIMESTAMPTZ NOT NULL
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE recruitment_notices (
                    id UUID PRIMARY KEY,
                    source_id UUID NOT NULL REFERENCES recruitment_sources(id) ON DELETE CASCADE,
                    title VARCHAR(400) NOT NULL,
                    organization VARCHAR(160) NOT NULL DEFAULT '',
                    advertisement_number VARCHAR(80) NOT NULL DEFAULT '',
                    application_url TEXT NOT NULL DEFAULT '',
                    pdf_url TEXT NOT NULL DEFAULT '',
                    summary TEXT NOT NULL DEFAULT '',
                    content_hash VARCHAR(64) NOT NULL DEFAULT '',
                    status VARCHAR(32) NOT NULL,
                    missing_fields JSON NOT NULL,
                    discovered_at TIMESTAMPTZ NOT NULL,
                    published_at TIMESTAMPTZ,
                    CONSTRAINT uq_notice_source_url UNIQUE (source_id, application_url)
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE recruitment_posts (
                    id UUID PRIMARY KEY,
                    notice_id UUID NOT NULL REFERENCES recruitment_notices(id) ON DELETE CASCADE,
                    title VARCHAR(240) NOT NULL,
                    vacancies INTEGER,
                    qualification_text TEXT NOT NULL DEFAULT '',
                    degree VARCHAR(120) NOT NULL DEFAULT '',
                    specialization VARCHAR(120) NOT NULL DEFAULT '',
                    min_marks DOUBLE PRECISION,
                    marks_scale VARCHAR(32) NOT NULL DEFAULT '',
                    min_age INTEGER,
                    max_age INTEGER,
                    age_cutoff DATE,
                    age_relaxation_note TEXT NOT NULL DEFAULT '',
                    required_exam VARCHAR(32) NOT NULL DEFAULT '',
                    min_exam_score INTEGER,
                    application_start DATE,
                    application_end DATE,
                    exam_date DATE,
                    fee_inr INTEGER
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE recruitment_notice_versions (
                    id UUID PRIMARY KEY,
                    notice_id UUID NOT NULL REFERENCES recruitment_notices(id) ON DELETE CASCADE,
                    title VARCHAR(400) NOT NULL DEFAULT '',
                    application_url TEXT NOT NULL DEFAULT '',
                    pdf_url TEXT NOT NULL DEFAULT '',
                    summary TEXT NOT NULL DEFAULT '',
                    created_at TIMESTAMPTZ NOT NULL
                )
                """
            )
        )
        conn.execute(
            text(
                """
                CREATE TABLE eligibility_profiles (
                    id UUID PRIMARY KEY,
                    user_id UUID NOT NULL UNIQUE REFERENCES users(id) ON DELETE CASCADE,
                    date_of_birth DATE,
                    degree VARCHAR(120) NOT NULL DEFAULT '',
                    discipline VARCHAR(120) NOT NULL DEFAULT '',
                    graduation_year INTEGER,
                    percentage DOUBLE PRECISION,
                    grading_scale VARCHAR(32) NOT NULL DEFAULT '',
                    cgpa DOUBLE PRECISION,
                    cgpa_scale DOUBLE PRECISION,
                    gate_score INTEGER,
                    gate_paper VARCHAR(32) NOT NULL DEFAULT '',
                    gate_year INTEGER,
                    ctet_qualified BOOLEAN,
                    ctet_paper VARCHAR(32) NOT NULL DEFAULT '',
                    updated_at TIMESTAMPTZ NOT NULL
                )
                """
            )
        )


