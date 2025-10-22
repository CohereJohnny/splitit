# Splitit Sprint Plan

## Project Overview

Splitit is a CLI utility for splitting large PDF files into smaller chunks. The project follows a sprint-based development workflow with OpenSpec for specification management.

## Sprint Roadmap

### Sprint 1: Core CLI and PDF Splitting (Current)
**Goal:** Implement basic PDF splitting functionality with configurable parameters

**Key Deliverables:**
- Python project setup with UV
- CLI argument parsing (--max-size, --max-pages, --output-dir)
- Basic PDF analysis and splitting
- File I/O and error handling
- Initial test suite

**Success Criteria:**
- Can split a 100MB PDF by max-size
- Can split a 200-page PDF by max-pages
- Proper error messages for invalid inputs
- Output files are valid PDFs

### Sprint 2: Enhanced Features (Planned)
**Goal:** Add advanced splitting strategies and robustness

**Potential Features:**
- Target-size strategy (with variance)
- Pages-per-file strategy (equal distribution)
- Progress reporting for large files
- Better metadata preservation
- Support for encrypted PDFs
- Resume capability

### Sprint 3: Polish and Distribution (Planned)
**Goal:** Production-ready utility with documentation

**Potential Features:**
- Comprehensive test coverage
- Performance optimization
- Memory efficiency improvements
- Cross-platform testing
- Installation/distribution (PyPI)
- Complete user documentation

## Definition of Done

For each sprint:
- [ ] All planned tasks completed and marked in sprint_x_tasks.md
- [ ] Code builds/runs without errors
- [ ] Manual testing completed per testplan
- [ ] Sprint review section added to tasks.md
- [ ] Sprint report generated
- [ ] Changes committed and PR created
- [ ] PR merged to main
- [ ] Sprint tagged and archived

