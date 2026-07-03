# Design database
"""
Design Model
============

Represents an entire Verilog design.

A Design consists of one or more Verilog modules.

Example

design
│
├── top
├── alu
├── fifo
└── register
"""

from __future__ import annotations

from dataclasses import dataclass, field

from verisketch.database.module import Module


@dataclass(slots=True)
class Design:
    """
    Represents an entire Verilog design.
    """

    name: str = "Untitled"

    modules: list[Module] = field(default_factory=list)

    source_files: list[str] = field(default_factory=list)

    attributes: dict[str, str] = field(default_factory=dict)

    # ---------------------------------------------------------
    # Add
    # ---------------------------------------------------------

    def add_module(self, module: Module) -> None:
        """
        Add a module to the design.
        """

        if self.get_module(module.name) is not None:
            raise ValueError(
                f"Module '{module.name}' already exists."
            )

        self.modules.append(module)

    def add_source(self, filename: str) -> None:
        """
        Register a source file.
        """

        if filename not in self.source_files:
            self.source_files.append(filename)

    # ---------------------------------------------------------
    # Search
    # ---------------------------------------------------------

    def get_module(self, name: str) -> Module | None:
        """
        Find module by name.
        """

        for module in self.modules:
            if module.name == name:
                return module

        return None

    def has_module(self, name: str) -> bool:
        """
        Check if module exists.
        """

        return self.get_module(name) is not None

    # ---------------------------------------------------------
    # Hierarchy
    # ---------------------------------------------------------

    @property
    def module_names(self) -> list[str]:
        """
        Return module names.
        """

        return sorted(module.name for module in self.modules)

    @property
    def top_modules(self) -> list[Module]:
        """
        Return modules that are not instantiated
        by any other module.

        These are candidate top-level modules.
        """

        instantiated = set()

        for module in self.modules:

            for instance in module.instances:
                instantiated.add(instance.module_name)

        return [
            module
            for module in self.modules
            if module.name not in instantiated
        ]

    @property
    def top_module(self) -> Module | None:
        """
        Return the first detected top module.
        """

        tops = self.top_modules

        if tops:
            return tops[0]

        return None

    # ---------------------------------------------------------
    # Statistics
    # ---------------------------------------------------------

    @property
    def module_count(self) -> int:
        return len(self.modules)

    @property
    def source_count(self) -> int:
        return len(self.source_files)

    @property
    def instance_count(self) -> int:
        """
        Total instances across the design.
        """

        return sum(
            module.instance_count
            for module in self.modules
        )

    @property
    def signal_count(self) -> int:
        """
        Total signals across the design.
        """

        return sum(
            module.signal_count
            for module in self.modules
        )

    @property
    def port_count(self) -> int:
        """
        Total ports across the design.
        """

        return sum(
            module.port_count
            for module in self.modules
        )

    # ---------------------------------------------------------
    # Summary
    # ---------------------------------------------------------

    def summary(self) -> str:
        """
        Return formatted summary.
        """

        return (
            f"Design : {self.name}\n"
            f"Modules : {self.module_count}\n"
            f"Sources : {self.source_count}\n"
            f"Ports   : {self.port_count}\n"
            f"Signals : {self.signal_count}\n"
            f"Instances : {self.instance_count}"
        )

    # ---------------------------------------------------------
    # Representation
    # ---------------------------------------------------------

    def __iter__(self):
        return iter(self.modules)

    def __len__(self):
        return len(self.modules)

    def __contains__(self, name: str):
        return self.has_module(name)

    def __str__(self):
        return self.name

    def __repr__(self):
        return (
            f"Design("
            f"name='{self.name}', "
            f"modules={self.module_count})"
        )