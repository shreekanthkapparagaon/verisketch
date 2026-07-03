"""
Module Builder
==============

Builds Module objects from PyVerilog AST nodes.

Responsibilities
----------------
- Create Module objects
- Register modules in the Design database
- Update the parser context

Does NOT parse:
- Ports
- Signals
- Instances
- Assignments
- Always blocks
"""

from __future__ import annotations

from pyverilog.vparser.ast import ModuleDef

from verisketch.database.module import Module
from verisketch.parser.builders.base_builder import BaseBuilder
from verisketch.utils.logger import logger


class ModuleBuilder(BaseBuilder):
    """
    Builds Module objects.
    """

    def visit(self, node: ModuleDef) -> Module:
        """
        Build a Module from a ModuleDef AST node.

        Parameters
        ----------
        node : ModuleDef

        Returns
        -------
        Module
        """

        module = Module(
            name=node.name,
        )

        # Store in Design database
        self.design.add_module(module)

        # Make this the active module
        self.ctx.enter_module(module)

        logger.debug(
            f"Entered module: {module.name}"
        )

        return module

    # ------------------------------------------------------------------

    def finish(self) -> None:
        """
        Leave the current module.
        """

        if self.module is not None:

            logger.debug(
                f"Leaving module: {self.module.name}"
            )

        self.ctx.leave_module()