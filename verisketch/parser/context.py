"""
Parse Context
=============

Shared parsing context used by all builders during AST traversal.

The ParseContext acts as the single source of truth for the parser state.
Instead of every builder maintaining its own state, they all reference the
same context object.

Responsibilities
----------------
- Store the current Design
- Track the current Module
- Track the current source file
- Track the current AST node
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from verisketch.database.design import Design
from verisketch.database.module import Module


@dataclass(slots=True)
class ParseContext:
    """
    Shared parser state.
    """

    # Root design database
    design: Design

    # Current module being parsed
    current_module: Module | None = None

    # Current source file
    current_file: Path | None = None

    # Current AST node
    current_node: Any | None = None

    # Current line number (future use)
    current_line: int | None = None

    # Current column number (future use)
    current_column: int | None = None

    # ---------------------------------------------------------
    # Module
    # ---------------------------------------------------------

    def enter_module(self, module: Module) -> None:
        """
        Set the active module.
        """
        self.current_module = module

    def leave_module(self) -> None:
        """
        Clear the active module.
        """
        self.current_module = None

    # ---------------------------------------------------------
    # Source File
    # ---------------------------------------------------------

    def set_file(self, filename: str | Path) -> None:
        """
        Set the active source file.
        """
        self.current_file = Path(filename)

    # ---------------------------------------------------------
    # AST Node
    # ---------------------------------------------------------

    def set_node(self, node: Any) -> None:
        """
        Set the current AST node.
        """
        self.current_node = node

    # ---------------------------------------------------------
    # Reset
    # ---------------------------------------------------------

    def reset(self) -> None:
        """
        Reset transient parser state.

        Does NOT clear the Design database.
        """

        self.current_module = None
        self.current_file = None
        self.current_node = None
        self.current_line = None
        self.current_column = None