"""User database model."""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID, uuid4

from sqlalchemy import DateTime, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.db.models.mixins import TimestampMixin

if TYPE_CHECKING:
    from app.db.models.letter import Letter


class User(TimestampMixin, Base):
    """A Letterloom account owner."""

    __tablename__ = "users"

    __table_args__ = (
        Index("uq_users_email_normalized", "email_normalized", unique=True),
    )

    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)

    # Keep the original trimmed email for display.
    email: Mapped[str] = mapped_column(String(320), nullable=False, unique=True)

    # Authentication fields.
    password_hash: Mapped[str | None] = mapped_column(String(512), nullable=True)
    email_verified_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    # Account information.
    display_name: Mapped[str | None] = mapped_column(String(200), nullable=True)

    # Initially nullable so existing accounts can be backfilled safely.
    email_normalized: Mapped[str | None] = mapped_column(
        String(320),
        nullable=True,
    )

    # Marks an account awaiting permanent deletion.
    deletion_requested_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        index=True,
    )

    letters: Mapped[list[Letter]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )