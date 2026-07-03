# Instance model
"""
Instance Model
==============

Represents a Verilog module instance.

Example:

alu u1(
    .a(a),
    .b(b),
    .y(sum)
);

Module Type : alu
Instance Name : u1
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Connection:
    """
    Represents a port-to-signal connection.

    Example:

        .clk(clk)
        .data(data_bus)
    """

    port: str
    signal: str

    def __str__(self) -> str:
        return f".{self.port}({self.signal})"


@dataclass(slots=True)
class Instance:
    """
    Represents a Verilog module instance.
    """

    module_name: str
    instance_name: str

    parameters: dict[str, str] = field(default_factory=dict)

    connections: list[Connection] = field(default_factory=list)

    attributes: dict[str, str] = field(default_factory=dict)

    def add_connection(self, port: str, signal: str) -> None:
        """
        Add a port connection.
        """

        self.connections.append(
            Connection(
                port=port,
                signal=signal,
            )
        )

    def get_signal(self, port: str) -> str | None:
        """
        Return signal connected to a port.
        """

        for connection in self.connections:
            if connection.port == port:
                return connection.signal

        return None

    def get_port(self, signal: str) -> str | None:
        """
        Return port connected to a signal.
        """

        for connection in self.connections:
            if connection.signal == signal:
                return connection.port

        return None

    @property
    def connection_count(self) -> int:
        return len(self.connections)

    def __str__(self) -> str:
        return (
            f"{self.module_name} "
            f"{self.instance_name}"
        )

    def __repr__(self) -> str:
        return (
            f"Instance("
            f"module='{self.module_name}', "
            f"name='{self.instance_name}', "
            f"connections={len(self.connections)})"
        )