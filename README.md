# Splitit

A command-line utility for splitting large PDF files into smaller chunks.

## Overview

Splitit helps you split PDFs that are larger than a specified size into smaller, more manageable files. Perfect for:
- Emailing large PDFs that exceed attachment limits
- Uploading documents to systems with file size restrictions
- Processing large scanned documents in smaller batches
- Archiving large PDFs in more manageable chunks

## Features

- **Flexible splitting strategies:**
  - ✅ Split by maximum file size (e.g., `--max-size 25` for 25MB chunks)
  - ✅ Split by maximum pages per file (e.g., `--max-pages 50`)
  - 🚧 Split by target file size with variance (planned for Sprint 2)
  - 🚧 Split by equal page distribution (planned for Sprint 2)
- **Smart processing:**
  - ✅ Preserves PDF metadata
  - ✅ Progress reporting during splitting
  - ✅ Comprehensive error handling with helpful messages
  - ✅ Memory-efficient handling of large files
- **Cross-platform:** Works on macOS, Linux, and Windows (requires Python 3.11+)

## Installation

### Requirements
- Python 3.11 or higher
- [UV](https://docs.astral.sh/uv/) package manager

### Install UV (if not already installed)

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Install Splitit

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/splitit.git
cd splitit

# UV will automatically create a virtual environment and install dependencies
uv sync
```

## Usage

### Basic Examples

```bash
# Split by max size (default: 50MB)
uv run splitit large_document.pdf

# Split with custom max size (25MB chunks)
uv run splitit document.pdf --max-size 25

# Split by max pages (50 pages per file)
uv run splitit document.pdf --max-pages 50

# Specify output directory
uv run splitit document.pdf --max-size 30 -o ./output
```

### Command-Line Options

```
positional arguments:
  input_file            Path to the input PDF file

options:
  -h, --help            Show help message and exit
  -s, --max-size MB     Maximum output file size in megabytes (default: 50)
  -p, --max-pages N     Maximum pages per output file
  -o, --output-dir DIR  Output directory (default: same as input file)
```

### Output Format

Output files are named with sequential part numbers:
- `document_part1.pdf`
- `document_part2.pdf`
- `document_part3.pdf`
- etc.

## Status

✅ **Sprint 1 Complete** - Core functionality implemented!

Current sprint: Sprint 1 (Python + UV + PyPDF2)

## Tech Stack

- **Python 3.11+** - Primary implementation language
- **UV** - Fast Python package and project manager
- **PyPDF2** - PDF processing library
- **argparse** - CLI argument parsing (Python stdlib)

## Development

This project follows a sprint-based development workflow with comprehensive specifications managed through [OpenSpec](https://github.com/openspec-dev/openspec).

### Active Change Proposals

- `add-split-parameters` - Configurable split parameters (CLI interface and PDF splitting logic)

### Project Structure

```
/openspec/              # Specifications and change proposals
  /changes/             # Active change proposals
  /specs/               # Current specifications
  project.md            # Project conventions and tech stack
/sprints/               # Sprint planning and tracking
  /archive/             # Completed sprints
/src/                   # Source code (to be created)
/tests/                 # Test files (to be created)
```

## Contributing

This is currently a personal project following a structured sprint workflow. The project uses OpenSpec for managing specifications and changes.

## License

TBD

## Documentation

- [Project Context](/openspec/project.md) - Tech stack, conventions, and constraints
- [OpenSpec Instructions](/openspec/AGENTS.md) - Specification workflow guide

---

**Note:** This project is in active development. The first sprint will establish the core CLI and PDF splitting functionality.

