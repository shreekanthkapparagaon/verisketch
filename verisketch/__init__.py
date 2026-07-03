"""
VeriSketch
===========

A professional Verilog RTL visualization tool.

Features
--------
- Verilog parser
- RTL hierarchy visualization
- Gate-level visualization
- Transistor-level visualization
- SVG / PNG / PDF export
- Interactive schematic generation

Author:
    Shreekant N.K.

License:
    MIT
"""

from importlib.metadata import version, PackageNotFoundError

try:
    __version__ = version("verisketch")
except PackageNotFoundError:
    # Running from source tree
    __version__ = "0.1.0"

__author__ = "Shreekant N.K."
__license__ = "MIT"
__project__ = "VeriSketch"

__all__ = [
    "__version__",
    "__author__",
    "__license__",
    "__project__",
]