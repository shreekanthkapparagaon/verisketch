"""
VeriSketch Entry Point
======================

Allows the package to be executed directly:

    python -m verisketch

This module simply forwards execution to the CLI.
"""

from verisketch.cli.main import cli


def main() -> None:
    """Application entry point."""
    cli()


if __name__ == "__main__":
    main()