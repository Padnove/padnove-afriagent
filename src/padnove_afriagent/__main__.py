"""Command-line entry point for Padnove AfriAgent."""

from padnove_afriagent import __version__


def main() -> None:
    """Display basic project information."""
    print(f"Padnove AfriAgent {__version__}")
    print("Open-source AI agents for African businesses.")


if __name__ == "__main__":
    main()