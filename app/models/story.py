from __future__ import annotations

import uuid
from datetime import datetime

from sqlalchemy import String, Text, DateTime, ForeignKey, Integer

from sqlalchemy.dialects.postgresql import JSONB

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.quest import Quest


class Story(Base):
    __tablename__ = "stories"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    user: Mapped["User"] = relationship(
        "User",
        back_populates="stories",
    )

    title: Mapped[str] = mapped_column(
        String(200)
    )

    world_name: Mapped[str] = mapped_column(
        String(200)
    )

    summary: Mapped[str] = mapped_column(
        Text
    )

    story_data: Mapped[dict] = mapped_column(
        JSONB
    )

    current_level: Mapped[int] = mapped_column(
        Integer,
        default=1,
        server_default="1",
    )

    total_experience: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default="0",
    )

    completed_quest_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
        server_default="0",
    )

    events = relationship(
        "StoryEvent",
        back_populates="story",
        cascade="all, delete-orphan",
    )

    quests: Mapped[list["Quest"]] = relationship(
        "Quest",
        back_populates="story",
        cascade="all, delete-orphan",
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )