from padnove_afriagent.conversation.role import Role


def test_role_values() -> None:
    assert Role.USER.value == "user"
    assert Role.SYSTEM.value == "system"
    assert Role.ASSISTANT.value == "assistant"
    assert Role.TOOL.value == "tool"