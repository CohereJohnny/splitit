# cli-parameters Specification

## Purpose
TBD - created by archiving change add-split-parameters. Update Purpose after archive.
## Requirements
### Requirement: Input File Parameter
The system SHALL accept a positional argument specifying the path to the input PDF file.

#### Scenario: Valid file path provided
- **WHEN** user runs `splitit /path/to/file.pdf`
- **THEN** the system reads the specified PDF file

#### Scenario: File does not exist
- **WHEN** user provides a non-existent file path
- **THEN** the system exits with error "File not found: {path}"

#### Scenario: File is not a PDF
- **WHEN** user provides a non-PDF file
- **THEN** the system exits with error "Invalid PDF file: {path}"

### Requirement: Max Size Parameter
The system SHALL support a `--max-size` (or `-s`) parameter to specify the maximum output file size in megabytes.

#### Scenario: Max size specified
- **WHEN** user runs `splitit input.pdf --max-size 25`
- **THEN** the system splits the PDF ensuring no output file exceeds 25MB

#### Scenario: Invalid max size value
- **WHEN** user provides a non-numeric or negative value for max-size
- **THEN** the system exits with error "Invalid max-size: must be positive number"

#### Scenario: Max size too small
- **WHEN** user specifies a max-size smaller than a single page
- **THEN** the system exits with error "Max size too small: PDF contains pages larger than {size}MB"

### Requirement: Target Size Parameter
The system SHALL support a `--target-size` (or `-t`) parameter to specify a target output file size in megabytes with allowable variance.

#### Scenario: Target size specified
- **WHEN** user runs `splitit input.pdf --target-size 40`
- **THEN** the system splits the PDF aiming for approximately 40MB chunks (±20% variance allowed)

#### Scenario: Target size conflicts with max size
- **WHEN** user specifies both `--target-size` and `--max-size`
- **THEN** the system exits with error "Cannot specify both --target-size and --max-size"

### Requirement: Max Pages Parameter
The system SHALL support a `--max-pages` (or `-p`) parameter to specify the maximum number of pages per output file.

#### Scenario: Max pages specified
- **WHEN** user runs `splitit input.pdf --max-pages 50`
- **THEN** the system splits the PDF with maximum 50 pages per output file

#### Scenario: Max pages conflicts with size parameters
- **WHEN** user specifies both `--max-pages` and any size parameter
- **THEN** the system exits with error "Cannot specify both page-based and size-based parameters"

### Requirement: Pages Per File Parameter
The system SHALL support a `--pages-per-file` parameter to distribute pages equally across output files.

#### Scenario: Pages per file specified
- **WHEN** user runs `splitit input.pdf --pages-per-file 25`
- **THEN** the system creates output files with exactly 25 pages each (last file may have fewer)

#### Scenario: Pages per file conflicts with max pages
- **WHEN** user specifies both `--pages-per-file` and `--max-pages`
- **THEN** the system exits with error "Cannot specify both --pages-per-file and --max-pages"

### Requirement: Output Directory Parameter
The system SHALL support an `--output-dir` (or `-o`) parameter to specify where output files are written.

#### Scenario: Output directory specified
- **WHEN** user runs `splitit input.pdf -o /path/to/output`
- **THEN** the system writes all output files to `/path/to/output/`

#### Scenario: Output directory does not exist
- **WHEN** user specifies a non-existent output directory
- **THEN** the system creates the directory if possible, or exits with error if creation fails

#### Scenario: No output directory specified
- **WHEN** user does not provide `--output-dir`
- **THEN** the system writes output files to the same directory as the input file

### Requirement: Default Behavior
The system SHALL use sensible defaults when no split parameters are specified.

#### Scenario: No parameters specified
- **WHEN** user runs `splitit input.pdf` with no split parameters
- **THEN** the system uses `--max-size 50` as the default

### Requirement: Help Text
The system SHALL provide comprehensive help text via `--help` or `-h` flag.

#### Scenario: Help requested
- **WHEN** user runs `splitit --help`
- **THEN** the system displays usage information, parameter descriptions, and examples

#### Scenario: Example usage shown
- **WHEN** help text is displayed
- **THEN** it includes at least 3 example commands demonstrating different parameters

