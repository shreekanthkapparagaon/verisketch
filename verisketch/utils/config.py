# Config
"""
VeriSketch Configuration
========================

Central configuration values used across the application.

Do NOT hardcode values elsewhere in the project.
Always import them from this module.
"""

from __future__ import annotations

from pathlib import Path

###############################################################################
# Project
###############################################################################

PROJECT_NAME = "VeriSketch"
VERSION = "0.1.0"

###############################################################################
# Directories
###############################################################################

PROJECT_ROOT = Path.cwd()

DIST_DIR = PROJECT_ROOT / "dist"

EXAMPLES_DIR = PROJECT_ROOT / "examples"

LOG_DIR = PROJECT_ROOT / "logs"

TEMP_DIR = PROJECT_ROOT / ".cache"

###############################################################################
# Supported Files
###############################################################################

VERILOG_EXTENSIONS = {
    ".v",
    ".vh",
}

OUTPUT_FORMATS = {
    "svg",
    "png",
    "pdf",
    "dot",
}

###############################################################################
# Rendering Levels
###############################################################################

RENDER_LEVELS = {
    "module",
    "rtl",
    "gate",
    "transistor",
}

DEFAULT_RENDER_LEVEL = "module"

DEFAULT_OUTPUT_FORMAT = "svg"

###############################################################################
# Layout
###############################################################################

GRAPH_DIRECTION = "LR"

NODE_SPACING = 1.2

RANK_SPACING = 1.0

###############################################################################
# Drawing
###############################################################################

PORT_SPACING = 0.30

COMPONENT_PADDING = 0.40

WIRE_WIDTH = 2

###############################################################################
# Colors
###############################################################################

INPUT_COLOR = "#4CAF50"

OUTPUT_COLOR = "#2196F3"

WIRE_COLOR = "#444444"

MODULE_COLOR = "#F5F5F5"

GATE_COLOR = "#FFF59D"

REGISTER_COLOR = "#FFCC80"

MEMORY_COLOR = "#CE93D8"

###############################################################################
# Logging
###############################################################################

LOG_LEVEL = "INFO"

###############################################################################
# Parser
###############################################################################

ALLOW_MULTIPLE_TOPS = True

EXPAND_GENERATE_BLOCKS = True

###############################################################################
# Renderer
###############################################################################

SHOW_BUS_WIDTH = True

SHOW_PORT_DIRECTION = True

SHOW_INSTANCE_NAME = True

AUTO_ROUTE = True

###############################################################################
# Helpers
###############################################################################


def ensure_directories() -> None:
    """
    Create required runtime directories.
    """

    DIST_DIR.mkdir(exist_ok=True)

    LOG_DIR.mkdir(exist_ok=True)

    TEMP_DIR.mkdir(exist_ok=True)