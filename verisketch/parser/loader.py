# Load Verilog files
"""
Verilog Source Loader
=====================

Responsible for:

- Loading Verilog source files
- Validating file paths
- Reading file contents

It does NOT parse Verilog.
"""

from __future__ import annotations

from pathlib import Path

from verisketch.utils.logger import logger
from verisketch.utils.config import VERILOG_EXTENSIONS


class VerilogLoader:
    """
    Loads Verilog source files.
    """

    def __init__(self) -> None:
        self.files: list[Path] = []

    # ---------------------------------------------------------
    # File Handling
    # ---------------------------------------------------------

    def add_file(self, filename: str | Path) -> Path:
        """
        Register a Verilog source file.
        """

        path = Path(filename)

        if not path.exists():
            raise FileNotFoundError(path)

        if path.suffix.lower() not in VERILOG_EXTENSIONS:
            raise ValueError(
                f"Unsupported file type: {path.suffix}"
            )

        path = path.resolve()

        if path not in self.files:
            self.files.append(path)

        logger.info(f"Loaded: {path.name}")

        return path

    # ---------------------------------------------------------

    def load(self, filename: str | Path) -> str:
        """
        Read a Verilog file.

        Returns
        -------
        str
            File contents.
        """

        path = self.add_file(filename)

        logger.info(f"Reading {path.name}")

        return path.read_text(encoding="utf-8")

    # ---------------------------------------------------------

    def load_all(self) -> dict[Path, str]:
        """
        Read all registered files.
        """

        data: dict[Path, str] = {}

        for path in self.files:
            logger.info(f"Reading {path.name}")

            data[path] = path.read_text(
                encoding="utf-8"
            )

        return data

    # ---------------------------------------------------------

    def clear(self) -> None:
        """
        Remove all registered files.
        """

        self.files.clear()

    # ---------------------------------------------------------

    @property
    def count(self) -> int:
        return len(self.files)

    def __iter__(self):
        return iter(self.files)

    def __len__(self):
        return len(self.files)