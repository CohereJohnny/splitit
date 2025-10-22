# Implementation Tasks: Add Split Parameters

## 1. Project Setup
- [ ] 1.1 Choose tech stack (Python/Go/Rust)
- [ ] 1.2 Initialize project with dependency manager (UV/go mod/cargo)
- [ ] 1.3 Set up basic project structure (src/, tests/, docs/)
- [ ] 1.4 Add PDF library dependency
- [ ] 1.5 Add CLI argument parsing library

## 2. CLI Parameter Parsing
- [ ] 2.1 Implement CLI argument parser with help text
- [ ] 2.2 Add `--max-size` / `-s` parameter (integer, MB)
- [ ] 2.3 Add `--target-size` / `-t` parameter (integer, MB)
- [ ] 2.4 Add `--max-pages` / `-p` parameter (integer)
- [ ] 2.5 Add `--pages-per-file` parameter (integer)
- [ ] 2.6 Add `--output-dir` / `-o` parameter (string, path)
- [ ] 2.7 Add positional argument for input PDF path
- [ ] 2.8 Implement parameter validation logic
- [ ] 2.9 Add default values (max-size: 50MB)

## 3. PDF Analysis Module
- [ ] 3.1 Implement PDF file reader
- [ ] 3.2 Calculate total page count
- [ ] 3.3 Calculate individual page sizes
- [ ] 3.4 Calculate cumulative file sizes
- [ ] 3.5 Handle corrupted/invalid PDF detection

## 4. Split Strategy Implementation
- [ ] 4.1 Implement max-size strategy (split when size exceeded)
- [ ] 4.2 Implement target-size strategy (aim for size with variance)
- [ ] 4.3 Implement max-pages strategy (split at page boundaries)
- [ ] 4.4 Implement pages-per-file strategy (equal distribution)
- [ ] 4.5 Add logic to determine split points

## 5. PDF Splitting Logic
- [ ] 5.1 Implement page range extraction
- [ ] 5.2 Write output PDFs with sequential naming
- [ ] 5.3 Preserve PDF metadata
- [ ] 5.4 Handle output directory creation
- [ ] 5.5 Implement progress reporting

## 6. Error Handling
- [ ] 6.1 Validate input file exists and is readable
- [ ] 6.2 Validate input file is valid PDF
- [ ] 6.3 Check disk space before writing
- [ ] 6.4 Handle permission errors
- [ ] 6.5 Provide helpful error messages

## 7. Testing
- [ ] 7.1 Create sample test PDFs (various sizes)
- [ ] 7.2 Test max-size strategy with 100MB PDF
- [ ] 7.3 Test max-pages strategy
- [ ] 7.4 Test parameter validation (conflicting params)
- [ ] 7.5 Test edge cases (1-page PDF, empty PDF)
- [ ] 7.6 Test error conditions

## 8. Documentation
- [ ] 8.1 Write README with usage examples
- [ ] 8.2 Add inline code documentation
- [ ] 8.3 Create usage examples document
- [ ] 8.4 Document all CLI parameters

