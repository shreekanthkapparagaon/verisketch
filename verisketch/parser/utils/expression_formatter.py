"""
Expression Formatter
====================

Converts PyVerilog AST expression nodes into readable Verilog strings.

Examples
--------
Identifier      -> clk
Pointer         -> data[3]
Partselect      -> data[7:0]
Concat          -> {a,b,c}
IntConst        -> 8'd10
"""

from __future__ import annotations

from pyverilog.vparser.ast import (
    Identifier,
    IntConst,
    FloatConst,
    StringConst,
    Pointer,
    Partselect,
    Concat,
    Repeat,
    UnaryOperator,
    Operator,
)


class ExpressionFormatter:
    """
    Convert AST expressions into Verilog text.
    """

    @classmethod
    def format(cls, node) -> str:
        """
        Convert an AST node into a Verilog expression.
        """

        if node is None:
            return ""

        # --------------------------------------------
        # Simple Values
        # --------------------------------------------

        if isinstance(node, Identifier):
            return node.name

        if isinstance(node, IntConst):
            return node.value

        if isinstance(node, FloatConst):
            return node.value

        if isinstance(node, StringConst):
            return f'"{node.value}"'

        # --------------------------------------------
        # Array Index
        # --------------------------------------------

        if isinstance(node, Pointer):

            return (
                f"{cls.format(node.var)}"
                f"[{cls.format(node.ptr)}]"
            )

        # --------------------------------------------
        # Bus Slice
        # --------------------------------------------

        if isinstance(node, Partselect):

            return (
                f"{cls.format(node.var)}"
                f"[{cls.format(node.msb)}:"
                f"{cls.format(node.lsb)}]"
            )

        # --------------------------------------------
        # Concatenation
        # --------------------------------------------

        if isinstance(node, Concat):

            values = ", ".join(
                cls.format(x)
                for x in node.list
            )

            return "{" + values + "}"

        # --------------------------------------------
        # Repeat
        # --------------------------------------------

        if isinstance(node, Repeat):

            return (
                "{"
                f"{cls.format(node.times)}"
                "{"
                f"{cls.format(node.value)}"
                "}"
                "}"
            )

        # --------------------------------------------
        # Unary Operators
        # --------------------------------------------

        if isinstance(node, UnaryOperator):

            return (
                node.__class__.__name__.lower()
                + "("
                + cls.format(node.right)
                + ")"
            )

        # --------------------------------------------
        # Binary Operators
        # --------------------------------------------

        if isinstance(node, Operator):

            left = cls.format(node.left)
            right = cls.format(node.right)

            return (
                f"({left} "
                f"{node.__class__.__name__} "
                f"{right})"
            )

        # --------------------------------------------
        # Unknown Node
        # --------------------------------------------

        return str(node)