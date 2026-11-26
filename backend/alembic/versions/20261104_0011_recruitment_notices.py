"""Recruitment notices, versions, and eligibility profiles.

Revision ID: 20261104_0011
Revises: 20261104_0010
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from app.core.migration_guard import has_table

revision = "20261104_0011"
down_revision = "20261104_0010"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if not has_table("recruitment_sources"):
        op.create_table(
        "recruitment_sources",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("code", sa.String(length=64), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("category", sa.String(length=32), nullable=False),
        sa.Column("homepage_url", sa.Text(), nullable=False),
        sa.Column("feed_url", sa.Text(), nullable=False),
        sa.Column("kind", sa.String(length=16), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("last_checked_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_error", sa.Text(), nullable=False),
        sa.Column("failure_count", sa.Integer(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("code"),
    )
    if not has_table("recruitment_notices"):
        op.create_table(
        "recruitment_notices",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("source_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("title", sa.String(length=400), nullable=False),
        sa.Column("organization", sa.String(length=160), nullable=False),
        sa.Column("advertisement_number", sa.String(length=80), nullable=False),
        sa.Column("application_url", sa.Text(), nullable=False),
        sa.Column("pdf_url", sa.Text(), nullable=False),
        sa.Column("summary", sa.Text(), nullable=False),
        sa.Column("content_hash", sa.String(length=64), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("missing_fields", sa.JSON(), nullable=False),
        sa.Column("discovered_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["source_id"], ["recruitment_sources.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("source_id", "application_url", name="uq_notice_source_url"),
    )
    if not has_table("recruitment_posts"):
        op.create_table(
        "recruitment_posts",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("notice_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("title", sa.String(length=240), nullable=False),
        sa.Column("vacancies", sa.Integer(), nullable=True),
        sa.Column("qualification_text", sa.Text(), nullable=False),
        sa.Column("degree", sa.String(length=120), nullable=False),
        sa.Column("specialization", sa.String(length=120), nullable=False),
        sa.Column("min_marks", sa.Float(), nullable=True),
        sa.Column("marks_scale", sa.String(length=32), nullable=False),
        sa.Column("min_age", sa.Integer(), nullable=True),
        sa.Column("max_age", sa.Integer(), nullable=True),
        sa.Column("age_cutoff", sa.Date(), nullable=True),
        sa.Column("age_relaxation_note", sa.Text(), nullable=False),
        sa.Column("required_exam", sa.String(length=32), nullable=False),
        sa.Column("min_exam_score", sa.Integer(), nullable=True),
        sa.Column("application_start", sa.Date(), nullable=True),
        sa.Column("application_end", sa.Date(), nullable=True),
        sa.Column("exam_date", sa.Date(), nullable=True),
        sa.Column("fee_inr", sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(["notice_id"], ["recruitment_notices.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    if not has_table("recruitment_notice_versions"):
        op.create_table(
        "recruitment_notice_versions",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("notice_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("title", sa.String(length=400), nullable=False),
        sa.Column("application_url", sa.Text(), nullable=False),
        sa.Column("pdf_url", sa.Text(), nullable=False),
        sa.Column("summary", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["notice_id"], ["recruitment_notices.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    if not has_table("eligibility_profiles"):
        op.create_table(
        "eligibility_profiles",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("user_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("date_of_birth", sa.Date(), nullable=True),
        sa.Column("degree", sa.String(length=120), nullable=False),
        sa.Column("discipline", sa.String(length=120), nullable=False),
        sa.Column("graduation_year", sa.Integer(), nullable=True),
        sa.Column("percentage", sa.Float(), nullable=True),
        sa.Column("grading_scale", sa.String(length=32), nullable=False),
        sa.Column("cgpa", sa.Float(), nullable=True),
        sa.Column("cgpa_scale", sa.Float(), nullable=True),
        sa.Column("gate_score", sa.Integer(), nullable=True),
        sa.Column("gate_paper", sa.String(length=32), nullable=False),
        sa.Column("gate_year", sa.Integer(), nullable=True),
        sa.Column("ctet_qualified", sa.Boolean(), nullable=True),
        sa.Column("ctet_paper", sa.String(length=32), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("user_id"),
    )


def downgrade() -> None:
    op.drop_table("eligibility_profiles")
    op.drop_table("recruitment_notice_versions")
    op.drop_table("recruitment_posts")
    op.drop_table("recruitment_notices")
    op.drop_table("recruitment_sources")
