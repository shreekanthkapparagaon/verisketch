# CLI commands
"""
CLI Commands
============

Implements the VeriSketch command line interface.

Commands
--------
parse
    Parse one or more Verilog source files.
"""

from __future__ import annotations

from pathlib import Path

import click
from pyverilog.vparser.parser import parse as pyverilog_parse

from verisketch.parser.visitor import ASTVisitor
from verisketch.utils.logger import logger


@click.command(
    name="parse",
    help="Parse one or more Verilog source files.",
)
@click.argument(
    "files",
    nargs=-1,
    type=click.Path(
        exists=True,
        dir_okay=False,
        path_type=Path,
    ),
)
def parse_command(files: tuple[Path, ...]) -> None:
    """
    Parse Verilog source files.

    Example
    -------

        verisketch parse top.v

        verisketch parse top.v alu.v fifo.v
    """

    if not files:
        raise click.UsageError(
            "Please specify at least one Verilog file."
        )

    logger.info("Starting parser...")

    file_list = [str(f.resolve()) for f in files]

    try:

        ast, _ = pyverilog_parse(file_list)

        visitor = ASTVisitor()

        design = visitor.visit(ast)

    except Exception as exc:
        logger.error(str(exc))
        raise click.Abort()

    logger.info("")
    logger.info("=" * 50)
    logger.info("Design Summary")
    logger.info("=" * 50)

    logger.info(design.summary())

    logger.info("")
    logger.info("Modules")

    for module in design:

        logger.info(f"  • {module.name}")

        logger.info(
            f"      Ports      : {module.port_count}"
        )

        logger.info(
            f"      Signals    : {module.signal_count}"
        )

        logger.info(
            f"      Instances  : {module.instance_count}"
        )

    logger.info("")
    logger.info("Parsing completed successfully.")