# Sprint 1 Tasks

## Goals

Implement core PDF splitting functionality with configurable parameters. Users should be able to split PDFs by max-size or max-pages with a simple CLI interface.

## Tasks

### 1. Project Setup
- [x] 1.1 Initialize Python project with UV (pyproject.toml)
- [x] 1.2 Add PyPDF2 dependency
- [x] 1.3 Set up basic project structure (src/splitit/)
- [x] 1.4 Create __main__.py for CLI entry point

### 2. CLI Parameter Parsing
- [x] 2.1 Implement argument parser with help text
- [x] 2.2 Add positional argument for input PDF path
- [x] 2.3 Add `--max-size` / `-s` parameter (MB)
- [x] 2.4 Add `--max-pages` / `-p` parameter
- [x] 2.5 Add `--output-dir` / `-o` parameter
- [x] 2.6 Implement parameter validation (mutual exclusivity)
- [x] 2.7 Set default behavior (max-size: 50MB)

### 3. PDF Analysis Module
- [x] 3.1 Create pdf_analyzer.py module
- [x] 3.2 Implement function to read PDF and get page count
- [x] 3.3 Implement function to calculate file size per page
- [x] 3.4 Add basic PDF validation (is valid PDF?)
- [x] 3.5 Handle encrypted PDF detection

### 4. Split Strategy Implementation
- [x] 4.1 Create splitter.py module
- [x] 4.2 Implement max-size splitting strategy
- [x] 4.3 Implement max-pages splitting strategy
- [x] 4.4 Calculate split points based on strategy
- [x] 4.5 Generate output filenames (input_part1.pdf, input_part2.pdf, etc.)

### 5. PDF Splitting Logic
- [x] 5.1 Implement page extraction for given ranges
- [x] 5.2 Write output PDFs to disk
- [x] 5.3 Handle output directory creation
- [x] 5.4 Preserve basic PDF metadata
- [x] 5.5 Add simple progress output (e.g., "Processing page 10/100...")

### 6. Error Handling
- [x] 6.1 Validate input file exists and is readable
- [x] 6.2 Validate input is valid PDF
- [x] 6.3 Handle permission errors (read/write)
- [x] 6.4 Provide helpful error messages
- [x] 6.5 Add try/except blocks around PDF operations

### 7. Testing
- [ ] 7.1 Manual test: Split 100MB PDF by max-size
- [ ] 7.2 Manual test: Split 200-page PDF by max-pages
- [ ] 7.3 Test error cases (missing file, invalid PDF)
- [ ] 7.4 Verify output PDFs open correctly
- [ ] 7.5 Test on macOS

### 8. Documentation
- [ ] 8.1 Update README with installation instructions
- [ ] 8.2 Add usage examples to README
- [ ] 8.3 Document CLI parameters
- [ ] 8.4 Add docstrings to main functions

## Progress

### Implementation Complete (2025-10-22)
- ✅ Set up Python project with UV
- ✅ Implemented CLI with argparse (--max-size, --max-pages, --output-dir)
- ✅ Created pdf_analyzer module for PDF analysis and validation
- ✅ Created splitter module with SplitStrategy enum
- ✅ Implemented both max-size and max-pages splitting strategies
- ✅ Added progress reporting and metadata preservation
- ✅ Comprehensive error handling with helpful messages
- ✅ Help text with usage examples

All core functionality is implemented. Ready for manual testing.

## Sprint Review

<!-- Will be completed at end of sprint -->

