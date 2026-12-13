"""Research project and competitor tracking models."""

from datetime import datetime
from typing import Any
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, String, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, JSONBType, TimestampMixin, UUIDPrimaryKeyMixin, utc_now


class ResearchProject(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """A scoped market/competitor research project inside a workspace."""

    __tablename__ = "research_projects"

    workspace_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("workspaces.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    industry: Mapped[str | None] = mapped_column(String(120), nullable=True)
    country: Mapped[str | None] = mapped_column(String(10), nullable=True)
    category: Mapped[str | None] = mapped_column(String(120), nullable=True)
    settings_json: Mapped[dict[str, Any]] = mapped_column(JSONBType, default=dict, nullable=False)

    competitor_links: Mapped[list["ProjectCompetitor"]] = relationship(
        back_populates="project",
        cascade="all, delete-orphan",
    )


class Competitor(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    """Tracked competitor brand within a workspace."""

    __tablename__ = "competitors"

    workspace_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("workspaces.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    domain: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    country: Mapped[str | None] = mapped_column(String(10), nullable=True)
    public_profile_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)

    project_links: Mapped[list["ProjectCompetitor"]] = relationship(
        back_populates="competitor",
        cascade="all, delete-orphan",
    )


class ProjectCompetitor(Base):
    """Association between a research project and tracked competitors."""

    __tablename__ = "project_competitors"

    project_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("research_projects.id", ondelete="CASCADE"),
        primary_key=True,
    )
    competitor_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("competitors.id", ondelete="CASCADE"),
        primary_key=True,
    )
    added_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=utc_now,
        nullable=False,
    )

    project: Mapped[ResearchProject] = relationship(back_populates="competitor_links")
    competitor: Mapped[Competitor] = relationship(back_populates="project_links")
