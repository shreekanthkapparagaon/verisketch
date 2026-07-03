# CLI entry point
"""
VeriSketch CLI
==============

Main command-line interface for VeriSketch.

Examples
--------

Parse a design:

    verisketch parse top.v

Show help:

    verisketch --help

Show version:

    verisketch --version
"""

from __future__ import annotations

import click

from verisketch import __project__, __version__
from verisketch.cli.commands import parse_command
from verisketch.utils.config import ensure_directories


@click.group(
    context_settings={
        "help_option_names": ["-h", "--help"],
    }
)
@click.version_option(
    version=__version__,
    prog_name=__project__,
)
def cli() -> None:
    """
    VeriSketch

    Professional Verilog RTL Visualization Tool.
    """

    # Create runtime directories if needed
    ensure_directories()


# ----------------------------------------------------------------------
# Register Commands
# ----------------------------------------------------------------------

cli.add_command(parse_command)


# ----------------------------------------------------------------------
# Entry Point
# ----------------------------------------------------------------------

def main() -> None:
    """
    CLI entry point.
    """
    cli()


if __name__ == "__main__":
    main()