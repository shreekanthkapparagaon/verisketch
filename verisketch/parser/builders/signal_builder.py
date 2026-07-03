"""
Signal Builder
==============

Extracts internal signal declarations from the AST.

Currently Supported
-------------------
- wire
- reg

Future
------
- logic
- tri
- wand
- wor
- supply0
- supply1
"""

from __future__ import annotations

from pyverilog.vparser.ast import (
    Decl,
    Reg,
    Wire,
)

from verisketch.database.signal import (
    Signal,
    SignalType,
)

from verisketch.parser.builders.base_builder import BaseBuilder
from verisketch.utils.logger import logger


class SignalBuilder(BaseBuilder):
    """
    Builds Signal objects.
    """

    SIGNAL_TYPES = {
        Wire: SignalType.WIRE,
        Reg: SignalType.REG,
    }

    # ---------------------------------------------------------

    def visit(self, node: Decl) -> None:
        """
        Visit a declaration block.
        """

        if self.module is None:
            raise RuntimeError("No active module.")

        for declaration in node.list:

            signal_type = self.SIGNAL_TYPES.get(
                type(declaration)
            )

            if signal_type is None:
                continue

            signal = Signal(
                name=declaration.name,
                signal_type=signal_type,
            )

            # Width
            if declaration.width is not None:

                signal.msb = int(
                    declaration.width.msb.value
                )

                signal.lsb = int(
                    declaration.width.lsb.value
                )

            signal.signed = getattr(
                declaration,
                "signed",
                False,
            )

            self.module.add_signal(signal)

            logger.debug(
                f"{self.module.name}: {signal.declaration}"
            )