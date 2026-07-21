"""Conversation message model."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from uuid import UUID, uuid4

from .role import Role


@dataclass(frozen=True, slots=True)
class Message:
    """Represents a single message exchanged during a conversation."""

    role: Role
    content: str
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(
        default_factory=lambda: datetime.now(UTC)
    )