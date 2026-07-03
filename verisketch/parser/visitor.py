from __future__ import annotations

from pyverilog.vparser.ast import (
    Always,
    Assign,
    Decl,
    InstanceList,
    ModuleDef,
)

from verisketch.database.design import Design
from verisketch.parser.context import ParseContext
from verisketch.parser.builders import BuilderRegistry
from verisketch.utils.logger import logger


class ASTVisitor:
    """
    Walks the AST once and dispatches nodes to builders.
    """

    def __init__(self) -> None:

        design = Design()

        self.ctx = ParseContext(design)

        self.builders = BuilderRegistry(self.ctx)

    # -------------------------------------------------------------

    def visit(self, ast) -> Design:

        logger.info("Starting AST traversal...")

        for definition in ast.description.definitions:

            if isinstance(definition, ModuleDef):
                self._visit_module(definition)

        logger.info("AST traversal completed.")

        return self.ctx.design

    # -------------------------------------------------------------

    def _visit_module(self, node: ModuleDef) -> None:

        # Create module
        self.builders.module.visit(node)

        # Parse module ports
        self.builders.port.visit(node)

        # Walk module items
        for item in node.items:

            if isinstance(item, Decl):
                self.builders.signal.visit(item)

            elif isinstance(item, InstanceList):
                self.builders.instance.visit(item)

            elif isinstance(item, Assign):
                self.builders.assign.visit(item)

            elif isinstance(item, Always):
                self.builders.always.visit(item)

        self.builders.module.finish()