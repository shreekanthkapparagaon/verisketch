"""
Base Builder
============

Base class for all parser builders.

Each builder shares the same ParseContext instance,
which contains the current parsing state.
"""

from __future__ import annotations

from abc import ABC

from verisketch.parser.context import ParseContext


class BaseBuilder(ABC):
    """
    Base class for all builders.

    Every builder has access to the shared ParseContext.
    """

    def __init__(self, context: ParseContext) -> None:
        self.ctx = context

    # ------------------------------------------------------------------
    # Convenience Properties
    # ------------------------------------------------------------------

    @property
    def design(self):
        """Return the current Design."""
        return self.ctx.design

    @property
    def module(self):
        """Return the current Module."""
        return self.ctx.current_module

    @property
    def file(self):
        """Return the current source file."""
        return self.ctx.current_file

    @property
    def node(self):
        """Return the current AST node."""
        return self.ctx.current_node