# Port model
"""
Port Model
==========

Defines a module port.

A port represents an external connection to a Verilog module.

Example:

module alu(
    input clk,
    input rst,
    input [7:0] a,
    input [7:0] b,
    output [7:0] y
);

"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class PortDirection(Enum):
    """Supported port directions."""

    INPUT = "input"
    OUTPUT = "output"
    INOUT = "inout"


@dataclass(slots=True)
class Port:
    """
    Represents a module port.
    """

    name: str

    direction: PortDirection

    msb: int = 0

    lsb: int = 0

    signed: bool = False

    attributes: dict[str, str] = field(default_factory=dict)

    @property
    def width(self) -> int:
        """Return port width."""

        return abs(self.msb - self.lsb) + 1

    @property
    def is_bus(self) -> bool:
        """True if this port is a bus."""

        return self.width > 1

    @property
    def range(self) -> str:
        """Return Verilog range."""

        if self.width == 1:
            return ""

        return f"[{self.msb}:{self.lsb}]"

    @property
    def declaration(self) -> str:
        """Return a Verilog-style declaration."""

        parts = [self.direction.value]

        if self.signed:
            parts.append("signed")

        if self.is_bus:
            parts.append(self.range)

        parts.append(self.name)

        return " ".join(parts)

    def __str__(self) -> str:
        return self.declaration

    def __repr__(self) -> str:
        return (
            f"Port("
            f"name='{self.name}', "
            f"direction='{self.direction.value}', "
            f"width={self.width})"
        )