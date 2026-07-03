"""
Port Builder
============

Extracts module ports from a PyVerilog ModuleDef.
"""

from __future__ import annotations

from pyverilog.vparser.ast import (
    Input,
    Output,
    Inout,
    Ioport,
)

from verisketch.database.port import (
    Port,
    PortDirection,
)
from verisketch.parser.builders.base_builder import BaseBuilder
from verisketch.utils.logger import logger


class PortBuilder(BaseBuilder):
    """
    Builds Port objects for the current module.
    """

    # ---------------------------------------------------------

    def visit(self, module_node) -> None:
        """
        Extract all ports from a ModuleDef.
        """

        if self.module is None:
            raise RuntimeError("No active module.")

        if module_node.portlist is None:
            return

        for port in module_node.portlist.ports:

            if not isinstance(port, Ioport):
                continue

            declaration = port.first

            direction = self._direction(declaration)

            if direction is None:
                continue

            msb = 0
            lsb = 0

            if declaration.width is not None:

                msb = int(declaration.width.msb.value)
                lsb = int(declaration.width.lsb.value)

            new_port = Port(
                name=declaration.name,
                direction=direction,
                msb=msb,
                lsb=lsb,
                signed=getattr(declaration, "signed", False),
            )

            self.module.add_port(new_port)

            logger.debug(
                f"{self.module.name}: {new_port.declaration}"
            )

    # ---------------------------------------------------------

    @staticmethod
    def _direction(node):

        if isinstance(node, Input):
            return PortDirection.INPUT

        if isinstance(node, Output):
            return PortDirection.OUTPUT

        if isinstance(node, Inout):
            return PortDirection.INOUT

        return None