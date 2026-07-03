"""
Instance Builder
================

Extracts module instances from the PyVerilog AST.
"""

from __future__ import annotations

from pyverilog.vparser.ast import (
    InstanceList,
    PortArg,
)

from verisketch.database.instance import (
    Connection,
    Instance,
)
from verisketch.parser.builders.base_builder import BaseBuilder
from verisketch.parser.utils import ExpressionFormatter
from verisketch.utils.logger import logger


class InstanceBuilder(BaseBuilder):
    """
    Builds Instance objects for the current module.
    """

    def visit(self, node: InstanceList) -> None:
        """
        Extract all instances from an InstanceList node.
        """

        if self.module is None:
            raise RuntimeError("No active module.")

        module_type = node.module

        for ast_instance in node.instances:

            instance = Instance(
                module_name=module_type,
                instance_name=ast_instance.name,
            )

            # -------------------------------------------------
            # Parameters (Future)
            # -------------------------------------------------

            if ast_instance.parameterlist is not None:
                # TODO: ParameterBuilder
                pass

            # -------------------------------------------------
            # Port Connections
            # -------------------------------------------------

            for port in ast_instance.portlist:

                if not isinstance(port, PortArg):
                    continue

                connection = Connection(
                    port=port.portname,
                    signal=ExpressionFormatter.format(
                        port.argname
                    ),
                )

                instance.connections.append(connection)

            self.module.add_instance(instance)

            logger.debug(
                f"{self.module.name}: "
                f"{instance.module_name} "
                f"{instance.instance_name} "
                f"({instance.connection_count} connections)"
            )