# pdf-splitting Specification

## Purpose
TBD - created by archiving change add-split-parameters. Update Purpose after archive.
## Requirements
### Requirement: PDF Analysis
The system SHALL analyze the input PDF to determine page count and individual page sizes before splitting.

#### Scenario: Valid PDF analyzed
- **WHEN** a valid PDF is provided
- **THEN** the system determines total page count and size of each page

#### Scenario: Corrupted PDF detected
- **WHEN** a corrupted or invalid PDF is provided
- **THEN** the system exits with error "Corrupted PDF: unable to read file structure"

#### Scenario: Encrypted PDF detected
- **WHEN** an encrypted/password-protected PDF is provided
- **THEN** the system exits with error "Encrypted PDF not supported"

### Requirement: Size-Based Splitting
The system SHALL split PDFs based on file size constraints when size parameters are specified.

#### Scenario: Split by max size
- **WHEN** user specifies `--max-size 50` on a 120MB PDF
- **THEN** the system creates multiple output files, each ≤50MB

#### Scenario: Preserve page boundaries
- **WHEN** splitting by size
- **THEN** the system SHALL NOT split in the middle of a page

#### Scenario: Single large page exceeds max size
- **WHEN** a single page is larger than the specified max-size
- **THEN** that page becomes its own output file with warning logged

### Requirement: Page-Based Splitting
The system SHALL split PDFs based on page count when page parameters are specified.

#### Scenario: Split by max pages
- **WHEN** user specifies `--max-pages 50` on a 200-page PDF
- **THEN** the system creates 4 output files with 50, 50, 50, and 50 pages

#### Scenario: Split by pages per file
- **WHEN** user specifies `--pages-per-file 25` on a 90-page PDF
- **THEN** the system creates 4 output files with 25, 25, 25, and 15 pages

### Requirement: Output File Naming
The system SHALL generate output filenames with sequential numbering.

#### Scenario: Single input file split into multiple outputs
- **WHEN** `document.pdf` is split into 3 files
- **THEN** output files are named `document_part1.pdf`, `document_part2.pdf`, `document_part3.pdf`

#### Scenario: Output files already exist
- **WHEN** output files with the same names exist in the output directory
- **THEN** the system prompts for confirmation to overwrite or exits with error

### Requirement: Metadata Preservation
The system SHALL preserve PDF metadata in output files where possible.

#### Scenario: Original PDF has metadata
- **WHEN** splitting a PDF with author, title, and creation date
- **THEN** each output file retains the same metadata

### Requirement: Progress Reporting
The system SHALL provide progress feedback during splitting operations.

#### Scenario: Large PDF being processed
- **WHEN** splitting a PDF with >100 pages
- **THEN** the system displays progress indicator showing percentage complete

#### Scenario: Split completes successfully
- **WHEN** splitting finishes
- **THEN** the system outputs "Successfully created N files: [file1.pdf, file2.pdf, ...]"

### Requirement: Memory Efficiency
The system SHALL process large PDFs without loading the entire file into memory.

#### Scenario: Processing 500MB PDF
- **WHEN** splitting a 500MB PDF
- **THEN** the system memory usage remains <500MB throughout operation

### Requirement: Error Recovery
The system SHALL validate conditions before splitting and handle errors gracefully.

#### Scenario: Insufficient disk space
- **WHEN** estimated output size exceeds available disk space
- **THEN** the system exits with error "Insufficient disk space: need {X}MB, have {Y}MB"

#### Scenario: Write permission denied
- **WHEN** the output directory is not writable
- **THEN** the system exits with error "Permission denied: cannot write to {directory}"

#### Scenario: PDF becomes corrupted during processing
- **WHEN** an I/O error occurs while reading the PDF
- **THEN** the system exits with error and cleans up any partial output files

