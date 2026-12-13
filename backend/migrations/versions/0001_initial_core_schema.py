"""Initial core schema: workspaces, research projects, data sources, jobs, and source records.

Revision ID: 0001_initial_core_schema
Revises:
Create Date: 2026-12-13
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "0001_initial_core_schema"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

jsonb_type = sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql")


def upgrade() -> None:
    op.create_table(
        "users",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("email", sa.String(length=320), nullable=False),
        sa.Column("display_name", sa.String(length=150), nullable=True),
        sa.Column("password_hash", sa.String(length=255), nullable=True),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_users")),
    )
    op.create_index(op.f("ix_users_email"), "users", ["email"], unique=True)

    op.create_table(
        "data_sources",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("provider_key", sa.String(length=80), nullable=False),
        sa.Column("display_name", sa.String(length=150), nullable=False),
        sa.Column("access_mode", sa.String(length=64), nullable=False),
        sa.Column("enabled", sa.Boolean(), nullable=False),
        sa.Column("documentation_url", sa.String(length=2048), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_data_sources")),
    )
    op.create_index(op.f("ix_data_sources_provider_key"), "data_sources", ["provider_key"], unique=True)

    op.create_table(
        "workspaces",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=150), nullable=False),
        sa.Column("owner_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["owner_id"], ["users.id"], name=op.f("fk_workspaces_owner_id_users"), ondelete="RESTRICT"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_workspaces")),
    )
    op.create_index(op.f("ix_workspaces_owner_id"), "workspaces", ["owner_id"], unique=False)

    op.create_table(
        "workspace_members",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("workspace_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("user_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("role", sa.String(length=32), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], name=op.f("fk_workspace_members_user_id_users"), ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["workspace_id"], ["workspaces.id"], name=op.f("fk_workspace_members_workspace_id_workspaces"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_workspace_members")),
        sa.UniqueConstraint("workspace_id", "user_id", name="uq_workspace_members_workspace_user"),
    )
    op.create_index(op.f("ix_workspace_members_user_id"), "workspace_members", ["user_id"], unique=False)
    op.create_index(op.f("ix_workspace_members_workspace_id"), "workspace_members", ["workspace_id"], unique=False)

    op.create_table(
        "competitors",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("workspace_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("domain", sa.String(length=255), nullable=False),
        sa.Column("country", sa.String(length=10), nullable=True),
        sa.Column("public_profile_url", sa.String(length=2048), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["workspace_id"], ["workspaces.id"], name=op.f("fk_competitors_workspace_id_workspaces"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_competitors")),
    )
    op.create_index(op.f("ix_competitors_domain"), "competitors", ["domain"], unique=False)
    op.create_index(op.f("ix_competitors_workspace_id"), "competitors", ["workspace_id"], unique=False)

    op.create_table(
        "research_projects",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("workspace_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("industry", sa.String(length=120), nullable=True),
        sa.Column("country", sa.String(length=10), nullable=True),
        sa.Column("category", sa.String(length=120), nullable=True),
        sa.Column("settings_json", jsonb_type, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["workspace_id"], ["workspaces.id"], name=op.f("fk_research_projects_workspace_id_workspaces"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_research_projects")),
    )
    op.create_index(op.f("ix_research_projects_workspace_id"), "research_projects", ["workspace_id"], unique=False)

    op.create_table(
        "project_competitors",
        sa.Column("project_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("competitor_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("added_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["competitor_id"], ["competitors.id"], name=op.f("fk_project_competitors_competitor_id_competitors"), ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["project_id"], ["research_projects.id"], name=op.f("fk_project_competitors_project_id_research_projects"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("project_id", "competitor_id", name=op.f("pk_project_competitors")),
    )

    op.create_table(
        "collection_jobs",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("workspace_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("project_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("source_id", sa.Uuid(as_uuid=True), nullable=True),
        sa.Column("job_type", sa.String(length=80), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("attempts", sa.Integer(), nullable=False),
        sa.Column("max_attempts", sa.Integer(), nullable=False),
        sa.Column("input_json", jsonb_type, nullable=False),
        sa.Column("result_json", jsonb_type, nullable=True),
        sa.Column("error_json", jsonb_type, nullable=True),
        sa.Column("scheduled_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["project_id"], ["research_projects.id"], name=op.f("fk_collection_jobs_project_id_research_projects"), ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["source_id"], ["data_sources.id"], name=op.f("fk_collection_jobs_source_id_data_sources"), ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["workspace_id"], ["workspaces.id"], name=op.f("fk_collection_jobs_workspace_id_workspaces"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_collection_jobs")),
    )
    op.create_index(op.f("ix_collection_jobs_project_id"), "collection_jobs", ["project_id"], unique=False)
    op.create_index(op.f("ix_collection_jobs_source_id"), "collection_jobs", ["source_id"], unique=False)
    op.create_index(op.f("ix_collection_jobs_status"), "collection_jobs", ["status"], unique=False)
    op.create_index(op.f("ix_collection_jobs_workspace_id"), "collection_jobs", ["workspace_id"], unique=False)

    op.create_table(
        "source_records",
        sa.Column("id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("workspace_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("project_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("source_id", sa.Uuid(as_uuid=True), nullable=False),
        sa.Column("job_id", sa.Uuid(as_uuid=True), nullable=True),
        sa.Column("external_id", sa.String(length=255), nullable=True),
        sa.Column("record_type", sa.String(length=80), nullable=False),
        sa.Column("source_url", sa.String(length=2048), nullable=False),
        sa.Column("raw_payload", jsonb_type, nullable=False),
        sa.Column("payload_hash", sa.String(length=64), nullable=False),
        sa.Column("collection_method", sa.String(length=64), nullable=False),
        sa.Column("observed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("fetched_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["job_id"], ["collection_jobs.id"], name=op.f("fk_source_records_job_id_collection_jobs"), ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["project_id"], ["research_projects.id"], name=op.f("fk_source_records_project_id_research_projects"), ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["source_id"], ["data_sources.id"], name=op.f("fk_source_records_source_id_data_sources"), ondelete="RESTRICT"),
        sa.ForeignKeyConstraint(["workspace_id"], ["workspaces.id"], name=op.f("fk_source_records_workspace_id_workspaces"), ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id", name=op.f("pk_source_records")),
        sa.UniqueConstraint("project_id", "source_id", "payload_hash", name="uq_source_records_project_source_hash"),
    )
    op.create_index(op.f("ix_source_records_fetched_at"), "source_records", ["fetched_at"], unique=False)
    op.create_index(op.f("ix_source_records_job_id"), "source_records", ["job_id"], unique=False)
    op.create_index(op.f("ix_source_records_observed_at"), "source_records", ["observed_at"], unique=False)
    op.create_index(op.f("ix_source_records_payload_hash"), "source_records", ["payload_hash"], unique=False)
    op.create_index(op.f("ix_source_records_project_id"), "source_records", ["project_id"], unique=False)
    op.create_index(op.f("ix_source_records_record_type"), "source_records", ["record_type"], unique=False)
    op.create_index(op.f("ix_source_records_source_id"), "source_records", ["source_id"], unique=False)
    op.create_index(op.f("ix_source_records_workspace_id"), "source_records", ["workspace_id"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_source_records_workspace_id"), table_name="source_records")
    op.drop_index(op.f("ix_source_records_source_id"), table_name="source_records")
    op.drop_index(op.f("ix_source_records_record_type"), table_name="source_records")
    op.drop_index(op.f("ix_source_records_project_id"), table_name="source_records")
    op.drop_index(op.f("ix_source_records_payload_hash"), table_name="source_records")
    op.drop_index(op.f("ix_source_records_observed_at"), table_name="source_records")
    op.drop_index(op.f("ix_source_records_job_id"), table_name="source_records")
    op.drop_index(op.f("ix_source_records_fetched_at"), table_name="source_records")
    op.drop_table("source_records")

    op.drop_index(op.f("ix_collection_jobs_workspace_id"), table_name="collection_jobs")
    op.drop_index(op.f("ix_collection_jobs_status"), table_name="collection_jobs")
    op.drop_index(op.f("ix_collection_jobs_source_id"), table_name="collection_jobs")
    op.drop_index(op.f("ix_collection_jobs_project_id"), table_name="collection_jobs")
    op.drop_table("collection_jobs")

    op.drop_table("project_competitors")

    op.drop_index(op.f("ix_research_projects_workspace_id"), table_name="research_projects")
    op.drop_table("research_projects")

    op.drop_index(op.f("ix_competitors_workspace_id"), table_name="competitors")
    op.drop_index(op.f("ix_competitors_domain"), table_name="competitors")
    op.drop_table("competitors")

    op.drop_index(op.f("ix_workspace_members_workspace_id"), table_name="workspace_members")
    op.drop_index(op.f("ix_workspace_members_user_id"), table_name="workspace_members")
    op.drop_table("workspace_members")

    op.drop_index(op.f("ix_workspaces_owner_id"), table_name="workspaces")
    op.drop_table("workspaces")

    op.drop_index(op.f("ix_data_sources_provider_key"), table_name="data_sources")
    op.drop_table("data_sources")

    op.drop_index(op.f("ix_users_email"), table_name="users")
    op.drop_table("users")
