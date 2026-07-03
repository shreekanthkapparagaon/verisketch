# Module model
"""
Module Model
============

Represents a Verilog module.

Example:

module alu(
    input clk,
    input rst,
    input [7:0] a,
    input [7:0] b,
    output [7:0] y
);

endmodule
"""

from __future__ import annotations

from dataclasses import dataclass, field

from verisketch.database.instance import Instance
from verisketch.database.port import Port
from verisketch.database.signal import Signal


@dataclass(slots=True)
class Module:
    """
    Represents a Verilog module.
    """

    name: str

    filename: str = ""

    ports: list[Port] = field(default_factory=list)

    signals: list[Signal] = field(default_factory=list)

    instances: list[Instance] = field(default_factory=list)

    parameters: dict[str, str] = field(default_factory=dict)

    assigns: list[str] = field(default_factory=list)

    always_blocks: list[str] = field(default_factory=list)

    initial_blocks: list[str] = field(default_factory=list)

    attributes: dict[str, str] = field(default_factory=dict)

    # --------------------------------------------------------
    # Add Objects
    # --------------------------------------------------------

    def add_port(self, port: Port) -> None:
        self.ports.append(port)

    def add_signal(self, signal: Signal) -> None:
        self.signals.append(signal)

    def add_instance(self, instance: Instance) -> None:
        self.instances.append(instance)

    def add_parameter(self, name: str, value: str) -> None:
        self.parameters[name] = value

    def add_assign(self, expression: str) -> None:
        self.assigns.append(expression)

    def add_always(self, code: str) -> None:
        self.always_blocks.append(code)

    def add_initial(self, code: str) -> None:
        self.initial_blocks.append(code)

    # --------------------------------------------------------
    # Find Objects
    # --------------------------------------------------------

    def get_port(self, name: str) -> Port | None:
        for port in self.ports:
            if port.name == name:
                return port
        return None

    def get_signal(self, name: str) -> Signal | None:
        for signal in self.signals:
            if signal.name == name:
                return signal
        return None

    def get_instance(self, name: str) -> Instance | None:
        for instance in self.instances:
            if instance.instance_name == name:
                return instance
        return None

    # --------------------------------------------------------
    # Statistics
    # --------------------------------------------------------

    @property
    def port_count(self) -> int:
        return len(self.ports)

    @property
    def signal_count(self) -> int:
        return len(self.signals)

    @property
    def instance_count(self) -> int:
        return len(self.instances)

    @property
    def parameter_count(self) -> int:
        return len(self.parameters)

    # --------------------------------------------------------
    # Convenience Properties
    # --------------------------------------------------------

    @property
    def inputs(self) -> list[Port]:
        return [
            p
            for p in self.ports
            if p.direction.value == "input"
        ]

    @property
    def outputs(self) -> list[Port]:
        return [
            p
            for p in self.ports
            if p.direction.value == "output"
        ]

    @property
    def inouts(self) -> list[Port]:
        return [
            p
            for p in self.ports
            if p.direction.value == "inout"
        ]

    # --------------------------------------------------------
    # Representation
    # --------------------------------------------------------

    def summary(self) -> str:
        return (
            f"{self.name}\n"
            f"  Ports      : {self.port_count}\n"
            f"  Signals    : {self.signal_count}\n"
            f"  Instances  : {self.instance_count}\n"
            f"  Parameters : {self.parameter_count}"
        )

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return (
            f"Module("
            f"name='{self.name}', "
            f"ports={self.port_count}, "
            f"signals={self.signal_count}, "
            f"instances={self.instance_count})"
        )