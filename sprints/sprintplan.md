# Splitit Sprint Plan

## Project Overview

Splitit is a CLI utility for splitting large PDF files into smaller chunks. The project follows a sprint-based development workflow with OpenSpec for specification management.

## Sprint Roadmap

### Sprint 1: Core CLI and PDF Splitting ✅ COMPLETE
**Status:** Completed October 2025  
**Duration:** 1 day  
**Goal:** Implement basic PDF splitting functionality with configurable parameters

**Key Deliverables:** ✅ All delivered
- ✅ Python project setup with UV (PyPDF2 3.0.1)
- ✅ CLI argument parsing (--max-size, --max-pages, --output-dir)
- ✅ PDF analysis and splitting (size-based and page-based strategies)
- ✅ File I/O and error handling
- ✅ Comprehensive test suite (8/8 tests passed)

**Success Criteria:** ✅ All met
- ✅ Can split a 94MB PDF by max-size (tested: 2 files created)
- ✅ Can split a 503-page PDF by max-pages (tested: 6 files created)
- ✅ Proper error messages for invalid inputs
- ✅ Output files are valid PDFs (verified in Preview)

**Artifacts:**
- [Sprint Report](sprint_1/sprint_1_report.md) - Comprehensive final report
- [Test Results](sprint_1/sprint_1_testplan.md) - 100% test pass rate
- [Implementation](sprint_1/sprint_1_tasks.md) - 44/44 tasks complete

### Sprint 2: Enhanced Features (Planned)
**Status:** Not started  
**Goal:** Add advanced splitting strategies and robustness

**Planned Features:**
- Target-size strategy (with variance)
- Pages-per-file strategy (equal distribution)
- Enhanced progress reporting (percentage, ETA)
- Cross-platform testing (Windows, Linux)
- Better handling of variable page sizes
- Unit test suite for core functions

**Deferred from Sprint 1:**
- Support for encrypted PDFs
- Resume capability

### Sprint 3: Polish and Distribution (Planned)
**Status:** Not started  
**Goal:** Production-ready distribution and optimization

**Planned Features:**
- Performance optimization for very large files (>1GB)
- PyPI package distribution
- Automated CI/CD pipeline
- Optional GUI wrapper
- Comprehensive documentation site
- Video tutorials/demos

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

### Sprint 1 DoD Status: ✅ Complete
- [x] All 44 tasks completed
- [x] Code runs without errors
- [x] 8/8 tests passed (100% pass rate)
- [x] Sprint review completed
- [x] Sprint report generated (260 lines)
- [x] All changes committed to sprint-1 branch
- [ ] **NEXT:** PR merged to main
- [ ] **NEXT:** Sprint tagged
- [ ] **NEXT:** Sprint directory archived

