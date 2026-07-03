# Signal model
"""
Signal Model
============

Defines an internal Verilog signal.

Supported signal types:
- wire
- reg
- logic
- tri
- supply0
- supply1
- wand
- wor

Examples:

wire clk;
wire [7:0] data;
reg [3:0] state;
logic valid;
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class SignalType(Enum):
    """Supported Verilog signal types."""

    WIRE = "wire"
    REG = "reg"
    LOGIC = "logic"

    TRI = "tri"

    WAND = "wand"
    WOR = "wor"

    SUPPLY0 = "supply0"
    SUPPLY1 = "supply1"


@dataclass(slots=True)
class Signal:
    """
    Represents an internal signal or net.
    """

    name: str

    signal_type: SignalType = SignalType.WIRE

    msb: int = 0

    lsb: int = 0

    signed: bool = False

    default_value: str | None = None

    drivers: list[str] = field(default_factory=list)

    loads: list[str] = field(default_factory=list)

    attributes: dict[str, str] = field(default_factory=dict)

    @property
    def width(self) -> int:
        """Signal width."""

        return abs(self.msb - self.lsb) + 1

    @property
    def is_bus(self) -> bool:
        """True if signal is a bus."""

        return self.width > 1

    @property
    def range(self) -> str:
        """Verilog bus range."""

        if self.width == 1:
            return ""

        return f"[{self.msb}:{self.lsb}]"

    @property
    def declaration(self) -> str:
        """Verilog declaration."""

        parts = [self.signal_type.value]

        if self.signed:
            parts.append("signed")

        if self.is_bus:
            parts.append(self.range)

        parts.append(self.name)

        return " ".join(parts)

    def add_driver(self, source: str) -> None:
        """Register a driving source."""

        if source not in self.drivers:
            self.drivers.append(source)

    def add_load(self, destination: str) -> None:
        """Register a load."""

        if destination not in self.loads:
            self.loads.append(destination)

    def __str__(self) -> str:
        return self.declaration

    def __repr__(self) -> str:
        return (
            f"Signal("
            f"name='{self.name}', "
            f"type='{self.signal_type.value}', "
            f"width={self.width})"
        )