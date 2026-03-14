"""Entry point for `python -m connect4`."""


def main() -> None:  # pragma: no cover — launches the Textual event loop
    """Start the Connect 4 TUI."""
    from connect4.app import Connect4App

    Connect4App().run()


if __name__ == "__main__":  # pragma: no cover
    main()
