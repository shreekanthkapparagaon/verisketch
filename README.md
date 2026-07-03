# VeriSketch

> Professional Verilog Visualization Tool for RTL, Gate-Level, and Transistor-Level Designs.

VeriSketch is an open-source Python tool that converts Verilog HDL into clean, understandable visual diagrams. It is designed for students, engineers, educators, and hardware designers who want to visualize digital circuits directly from Verilog source code.

---

## Features

### Current (v0.1.0)

* Single-pass Verilog AST traversal
* Module extraction
* Port extraction
* Signal extraction
* Module instance extraction
* Builder-based parser architecture
* Extensible design database
* Command-line interface

### Planned

* Hierarchy diagrams
* RTL block diagrams
* Gate-level diagrams
* Transistor-level diagrams
* SVG export
* PNG export
* PDF export
* Interactive schematic viewer
* SystemVerilog support

---

## Project Architecture

```
Verilog Source
      │
      ▼
 PyVerilog Parser
      │
      ▼
   AST Visitor
      │
      ▼
 +--------------------+
 |   Builder Layer    |
 +--------------------+
 | Module Builder     |
 | Port Builder       |
 | Signal Builder     |
 | Instance Builder   |
 | Assign Builder     |
 | Always Builder     |
 +--------------------+
      │
      ▼
 Design Database
      │
      ▼
 Graph Builder
      │
      ▼
 Rendering Engine
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/shreekanthkapparagaon/verisketch.git
cd verisketch
```

Install dependencies:

```bash
uv sync
```

Run the CLI:

```bash
uv run python -m verisketch --help
```

---

## Example

Parse a Verilog design:

```bash
uv run python -m verisketch parse examples/top.v
```

Example output:

```
Design : Untitled

Modules : 2
Ports : 10
Signals : 4
Instances : 1

Module : alu
    Ports : 5
    Signals : 3
    Instances : 0

Module : top
    Ports : 5
    Signals : 1
    Instances : 1
```

---

## Roadmap

### v0.1.0 — Parser Foundation

* Complete parser architecture
* CLI
* Design database
* Module extraction
* Port extraction
* Signal extraction
* Instance extraction

### v0.2.0 — Hierarchy Visualization

* Graph database
* Hierarchy builder
* Graphviz renderer
* SVG export

### v0.3.0 — RTL Block Diagram

* RTL renderer
* Component layout
* Port placement

### v0.4.0 — Assignment Parsing

* Continuous assignments
* Expression parser

### v0.5.0 — Parameter Support

* Module parameters
* Parameter visualization

### v0.6.0 — Sequential Logic

* Always blocks
* Registers
* Flip-flops
* State machines

### v0.7.0 — Gate-Level Visualization

* Logic gates
* Net connections
* Optimized layouts

### v0.8.0 — Transistor-Level Visualization

* CMOS implementation
* NMOS/PMOS rendering

### v0.9.0 — Export Engine

* SVG
* PNG
* PDF

### v1.0.0

* Stable release
* Documentation
* Test coverage
* Continuous Integration

---

## Project Structure

```
verisketch/
│
├── verisketch/
│   ├── cli/
│   ├── database/
│   ├── parser/
│   ├── renderer/
│   ├── graph/
│   └── utils/
│
├── examples/
├── tests/
├── docs/
│
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Contributing

Contributions, bug reports, feature requests, and documentation improvements are welcome. As the project matures, contribution guidelines will be added.

---

## License

The license will be added before the first stable release.
