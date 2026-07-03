"""
Builder Registry
================

Registers and manages all parser builders.

The visitor should interact only with this registry,
not with individual builders.
"""

from __future__ import annotations

from collections.abc import Iterator

from verisketch.parser.context import ParseContext

from .always_builder import AlwaysBuilder
from .assign_builder import AssignBuilder
from .instance_builder import InstanceBuilder
from .module_builder import ModuleBuilder
from .parameter_builder import ParameterBuilder
from .port_builder import PortBuilder
from .signal_builder import SignalBuilder


class BuilderRegistry:
    """
    Holds every builder used during parsing.
    """

    def __init__(self, context: ParseContext) -> None:

        self.module = ModuleBuilder(context)
        self.port = PortBuilder(context)
        self.signal = SignalBuilder(context)
        self.instance = InstanceBuilder(context)
        self.assign = AssignBuilder(context)
        self.always = AlwaysBuilder(context)
        self.parameter = ParameterBuilder(context)

    def __iter__(self) -> Iterator:
        """
        Iterate over all builders.
        """

        return iter([
            self.module,
            self.port,
            self.signal,
            self.instance,
            self.assign,
            self.always,
            self.parameter,
        ])

