"""Tests for the base package."""

from padnove_afriagent import __version__


def test_package_version() -> None:
    """The package must expose its development version."""
    assert __version__ == "0.1.0.dev0"