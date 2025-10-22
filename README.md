# Splitit

A command-line utility for splitting large PDF files into smaller chunks.

## Overview

Splitit helps you split PDFs that are larger than a specified size into smaller, more manageable files. Perfect for:
- Emailing large PDFs that exceed attachment limits
- Uploading documents to systems with file size restrictions
- Processing large scanned documents in smaller batches
- Archiving large PDFs in more manageable chunks

## Features (Planned)

- **Flexible splitting strategies:**
  - Split by maximum file size (e.g., `--max-size 25` for 25MB chunks)
  - Split by target file size with variance (e.g., `--target-size 40`)
  - Split by maximum pages per file (e.g., `--max-pages 50`)
  - Split by equal page distribution (e.g., `--pages-per-file 25`)
- **Smart processing:**
  - Preserves PDF metadata
  - Memory-efficient handling of large files
  - Progress reporting for long operations
  - Comprehensive error handling
- **Cross-platform:** Works on macOS, Linux, and Windows

## Status

🚧 **In Active Development** - This project is in early development following a sprint-based workflow.

Current sprint: Sprint 1 (TBD - tech stack selection and initial implementation)

## Tech Stack (To Be Decided)

Options under consideration:
- **Python + UV** - Fast prototyping, rich PDF ecosystem
- **Go** - Single binary, good performance
- **Rust** - Maximum performance, memory safety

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

