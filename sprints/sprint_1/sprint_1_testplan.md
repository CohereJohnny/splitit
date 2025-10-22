# Sprint 1 Test Plan

## Test Environment
- **OS**: macOS 24.6.0
- **Python**: 3.11+
- **PDF Reader**: Preview (macOS), Adobe Reader

## Manual Test Cases

### TC-001: Split by Max Size (Happy Path)
**Objective:** Verify PDF can be split by max file size

**Prerequisites:**
- Sample PDF file >100MB

**Steps:**
1. Run: `uv run splitit test_100mb.pdf --max-size 50`
2. Check output directory
3. Verify 2+ output files created
4. Check each file is ≤50MB
5. Open each output PDF in Preview

**Expected:**
- Multiple output files created (test_100mb_part1.pdf, test_100mb_part2.pdf, etc.)
- Each file ≤50MB
- All files open successfully
- No missing pages

---

### TC-002: Split by Max Pages (Happy Path)
**Objective:** Verify PDF can be split by max pages per file

**Prerequisites:**
- Sample PDF file with 100+ pages

**Steps:**
1. Run: `uv run splitit test_200pages.pdf --max-pages 50`
2. Check output directory
3. Verify 4 output files created
4. Open each file and check page count

**Expected:**
- 4 output files created
- Files 1-3 have exactly 50 pages
- File 4 has remaining pages
- All pages accounted for

---

### TC-003: Default Behavior (No Parameters)
**Objective:** Verify default max-size of 50MB is used

**Prerequisites:**
- Sample PDF file >50MB

**Steps:**
1. Run: `uv run splitit test_80mb.pdf`
2. Check output files

**Expected:**
- Multiple files created with 50MB max size
- Same behavior as `--max-size 50`

---

### TC-004: Custom Output Directory
**Objective:** Verify files are written to specified directory

**Prerequisites:**
- Any sample PDF

**Steps:**
1. Run: `uv run splitit test.pdf --max-size 25 -o ./output`
2. Check that ./output directory exists
3. Verify files are in ./output directory

**Expected:**
- ./output directory created
- All output files in ./output/
- Original directory unchanged

---

### TC-005: Error - File Not Found
**Objective:** Verify helpful error for missing file

**Steps:**
1. Run: `uv run splitit nonexistent.pdf`

**Expected:**
- Error message: "File not found: nonexistent.pdf"
- Exit code: non-zero
- No output files created

---

### TC-006: Error - Invalid PDF
**Objective:** Verify helpful error for non-PDF file

**Prerequisites:**
- Create a .txt file renamed to .pdf

**Steps:**
1. Run: `uv run splitit fake.pdf`

**Expected:**
- Error message: "Invalid PDF file: fake.pdf"
- Exit code: non-zero
- No output files created

---

### TC-007: Error - Conflicting Parameters
**Objective:** Verify parameter validation

**Steps:**
1. Run: `uv run splitit test.pdf --max-size 50 --max-pages 25`

**Expected:**
- Error message about conflicting parameters
- Help text or suggestion displayed
- Exit code: non-zero

---

### TC-008: Help Text
**Objective:** Verify help is accessible and complete

**Steps:**
1. Run: `uv run splitit --help`

**Expected:**
- Usage information displayed
- All parameters documented
- Examples included
- Clear and readable format

---

## Test Results

| Test Case | Status | Date | Notes |
|-----------|--------|------|-------|
| TC-001    | ⏳     |      |       |
| TC-002    | ⏳     |      |       |
| TC-003    | ⏳     |      |       |
| TC-004    | ⏳     |      |       |
| TC-005    | ⏳     |      |       |
| TC-006    | ⏳     |      |       |
| TC-007    | ⏳     |      |       |
| TC-008    | ⏳     |      |       |

Legend: ⏳ Pending | ✅ Pass | ❌ Fail

---

## Issues Found

<!-- Document any bugs or issues discovered during testing -->

