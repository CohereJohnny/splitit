# Change Proposal: Add Configurable Split Parameters

## Why

Users need flexible control over how PDFs are split to accommodate different use cases. Some users need to split by file size (e.g., for email attachments with 25MB limits), while others need to split by page count (e.g., to create documents of exactly 10 pages each). Currently, there is no way to specify these splitting strategies.

## What Changes

- Add CLI parameters for split strategies:
  - `--max-size` / `-s`: Maximum output file size in MB (e.g., `50`, `25`)
  - `--target-size` / `-t`: Target output file size in MB (soft limit, allows some variance)
  - `--max-pages` / `-p`: Maximum pages per output file
  - `--pages-per-file`: Target pages per output file (equal distribution)
- Implement logic to calculate split points based on these parameters
- Add validation to ensure only compatible parameters are used together
- Provide sensible defaults (max-size: 50MB if no parameters specified)
- Add help text and examples for CLI usage

## Impact

**Affected specs:**
- `cli-parameters` (NEW) - CLI argument parsing and validation
- `pdf-splitting` (NEW) - Core PDF splitting logic with configurable strategies

**Affected code:**
- CLI entry point (new)
- PDF processing module (new)
- Parameter validation module (new)

**Breaking changes:** None (new implementation)

## Success Criteria

- Users can specify `--max-size 25` to split into chunks no larger than 25MB
- Users can specify `--max-pages 50` to split into chunks of max 50 pages
- Invalid parameter combinations are rejected with helpful error messages
- Default behavior (50MB max) works without specifying parameters
- Help text clearly explains all options

