# Logger
"""
VeriSketch Logger
=================

Central logging utilities used throughout the application.

Features
--------
- Rich colored console output
- Debug / Info / Warning / Error messages
- Progress status
- Optional file logging
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.logging import RichHandler

console = Console()


class Logger:
    """Application logger."""

    def __init__(
        self,
        name: str = "verisketch",
        level: int = logging.INFO,
        log_file: Optional[Path] = None,
    ) -> None:

        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)

        if self.logger.handlers:
            return

        formatter = logging.Formatter(
            fmt="%(message)s",
            datefmt="[%H:%M:%S]",
        )

        rich_handler = RichHandler(
            console=console,
            show_path=False,
            show_time=False,
            rich_tracebacks=True,
        )

        rich_handler.setFormatter(formatter)

        self.logger.addHandler(rich_handler)

        if log_file is not None:

            log_file.parent.mkdir(parents=True, exist_ok=True)

            file_handler = logging.FileHandler(log_file)

            file_handler.setFormatter(
                logging.Formatter(
                    "%(asctime)s | %(levelname)s | %(message)s"
                )
            )

            self.logger.addHandler(file_handler)

    def debug(self, message: str) -> None:
        self.logger.debug(message)

    def info(self, message: str) -> None:
        self.logger.info(message)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

    def error(self, message: str) -> None:
        self.logger.error(message)

    def critical(self, message: str) -> None:
        self.logger.critical(message)


logger = Logger()