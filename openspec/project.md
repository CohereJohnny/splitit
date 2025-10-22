# Project Context

## Purpose
Splitit is a command-line utility for splitting large PDF files into smaller chunks. The tool is designed to handle PDFs larger than 50 MB by intelligently splitting them into manageable file sizes while maintaining document integrity.

## Tech Stack

### Core Technologies
- **[Python/Go/Rust - TBD]** - Primary implementation language
- **UV** (if Python) - Fast Python package and project manager
- **PDF Processing Library** - [PyPDF2/pikepdf for Python, or native libraries for Go/Rust]

### Tech Stack Recommendations

**Python with UV** (Recommended for MVP):
- ✅ Fastest to prototype and iterate
- ✅ Rich PDF library ecosystem (PyPDF2, pikepdf, PyMuPDF)
- ✅ UV provides fast dependency management and project setup
- ✅ Easy cross-platform distribution
- ⚠️ Requires Python runtime on target system

**Go**:
- ✅ Single binary distribution (no runtime needed)
- ✅ Good performance and concurrency
- ✅ Cross-platform compilation built-in
- ⚠️ Smaller PDF library ecosystem
- ⚠️ More boilerplate code

**Rust**:
- ✅ Maximum performance and memory safety
- ✅ Single binary distribution
- ✅ Great CLI tooling (clap, indicatif)
- ⚠️ Steeper learning curve
- ⚠️ Limited mature PDF libraries

## Project Conventions

### Code Style

#### File and Module Naming
- **Python**: snake_case for modules and functions (e.g., `pdf_splitter.py`, `file_utils.py`)
- **Go**: camelCase for functions, PascalCase for exported items
- **Rust**: snake_case for modules/functions, PascalCase for types/traits
- **CLI commands**: kebab-case (e.g., `splitit split-file`)

#### Code Organization
- Separate concerns: CLI parsing, PDF processing, file I/O
- Keep functions small and focused (single responsibility)
- Use descriptive variable and function names
- Add docstrings/comments for public APIs

#### Code Quality
- Write readable code over performant code when tradeoff needed
- Implement comprehensive error handling with helpful messages
- Leave NO todos, placeholders, or missing functionality
- Fully implement all requested features
- Validate inputs early (file existence, size checks, permissions)
- Provide progress feedback for long-running operations

### Architecture Patterns

#### CLI Architecture
- **Command Parser**: Handle CLI arguments and options
- **PDF Processor**: Core logic for reading and splitting PDFs
- **File Manager**: Handle file I/O operations safely
- **Progress Reporter**: Provide user feedback during operations

#### Design Principles
- Fail fast with clear error messages
- Validate inputs before processing
- Handle edge cases (corrupted PDFs, permission errors, disk space)
- Support both interactive and scriptable usage
- Make operations resumable where possible

#### Project Structure
```
/src                 # Source code
  /cli               # CLI argument parsing and commands
  /pdf               # PDF processing logic
  /utils             # File I/O and helper functions
/tests               # Test files
/docs                # Documentation
/sprints             # Sprint planning and tracking
/examples            # Example PDFs for testing
```

### Testing Strategy

#### Manual Testing
- Test with various PDF sizes and formats per sprint testplan
- Build/compile verification must pass before merging
- Test on multiple platforms (macOS, Linux, Windows)
- Verify output PDFs open correctly in readers

#### Automated Testing
- Unit tests for PDF splitting logic
- Unit tests for file size calculations
- Integration tests with sample PDFs
- Edge case tests (encrypted PDFs, corrupted files, empty files)
- Performance tests with large files (>100MB)

### Git Workflow

#### Sprint-Based Development
- **Branch naming**: `sprint-X` for sprint work (e.g., `sprint-1`, `sprint-2`)
- **Sprint structure**: Each sprint has dedicated directory in `/sprints/sprint_x/`
- **Sprint files**:
  - `sprint_x_tasks.md` - Task tracking and progress
  - `sprint_x_testplan.md` - Test cases
  - `sprint_x_report.md` - Final summary

#### Commit Conventions
```
feat: Add new feature (closes task Y)
fix: Resolve BUG-XXX affecting component Z
refactor: Restructure authentication flow
docs: Update sprint documentation
chore: Update dependencies
```

#### Sprint Workflow
1. Create sprint branch from `main`
2. Commit code + documentation frequently to sprint branch
3. Create PR when sprint complete
4. Merge to `main` after build verification passes
5. Tag merge commit: `git tag sprint-x <commit-hash>`
6. Archive sprint directory to `/sprints/archive/`
7. Delete sprint branch

#### Bug Tracking
- Critical bugs logged in `/sprints/bug_swatting.md`
- Non-critical issues logged in `/sprints/tech_debt.md`
- New feature ideas logged in `/sprints/backlog.md`

## Domain Context

### Application Domain
- **PDF Processing**: Reading, analyzing, and splitting PDF documents
- **File Size Management**: Handling large files (>50MB) efficiently
- **Chunk Strategy**: Determining optimal split points (by page count or target size)

### Key Concepts
- **Source PDF**: Input file to be split
- **Chunk**: Output PDF containing subset of pages from source
- **Target Size**: Maximum size for output chunks (default: 50MB)
- **Split Strategy**: Method for dividing PDF (equal pages, target size, custom ranges)

### Use Cases
1. Email large PDFs that exceed attachment limits
2. Upload large documents to systems with file size restrictions
3. Process large scanned documents in smaller batches
4. Archive large PDFs in more manageable chunks

## Important Constraints

### Technical Constraints
- Must preserve PDF integrity (no data loss)
- Must handle large files without loading entire file into memory
- Must work cross-platform (macOS, Linux, Windows)
- Output PDFs must be readable by standard PDF viewers
- Build/compile must complete without errors before deployment

### Development Constraints
- Follow sprint-based workflow strictly
- Do not address non-critical deviations during sprint
- Document all architectural changes
- Keep sprint tasks updated in real-time

### Performance Constraints
- Should process files efficiently (aim for <30 seconds per 100MB)
- Memory usage should stay reasonable (< 500MB for processing)
- Support files up to 1GB in size

## External Dependencies

### PDF Libraries (by Language)

**Python Options:**
- **PyPDF2** - Pure Python, easy to use, good for basic operations
- **pikepdf** - C++ backed (QPDF), fast, handles complex PDFs
- **PyMuPDF (fitz)** - Very fast, comprehensive features

**Go Options:**
- **unidoc/unipdf** - Commercial with free tier, comprehensive
- **pdfcpu** - Open source, pure Go

**Rust Options:**
- **lopdf** - Low-level PDF manipulation
- **printpdf** - PDF creation and manipulation
  
### Development Tools
- **UV** (Python) - Fast package and project manager
- **pytest** (Python) / **testing** (Go) / **cargo test** (Rust) - Testing frameworks
- **OpenSpec** - Specification and change management
- **GitHub Actions** - CI/CD for builds and tests

### Future Integrations
- GUI wrapper (optional)
- Web service API (optional)
- Cloud storage integration (S3, GCS)
- OCR for scanned PDFs
