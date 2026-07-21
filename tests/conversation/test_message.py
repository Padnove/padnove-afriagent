from datetime import UTC

from padnove_afriagent.conversation import Message, Role


def test_message_creation() -> None:
    message = Message(
        role=Role.USER,
        content="Hello, AfriAgent!",
    )

    assert message.role is Role.USER
    assert message.content == "Hello, AfriAgent!"


def test_message_has_uuid() -> None:
    message = Message(
        role=Role.USER,
        content="Hello",
    )

    assert message.id is not None


def test_message_timestamp_is_utc() -> None:
    message = Message(
        role=Role.USER,
        content="Hello",
    )

    assert message.created_at.tzinfo == UTC