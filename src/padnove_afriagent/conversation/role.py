"""Conversation roles used throughout the framework."""
from enum import StrEnum


class Role(StrEnum):
    """Represents the author of a conversation message."""

    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"
    TOOL = "tool"