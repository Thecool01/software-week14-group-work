Task 09 Evidence Package
Verification date: 3 December 2026 (Asia/Qyzylorda, UTC+05:00)

Main deliverable
Task_09_Resolve_and_Merge_Safely.docx
28 pages, Times New Roman, 12 pt body text, 14 numbered sections.
Contains all 33 genuine screenshot files as original embedded PNG assets.

Verified commit
d9d3cc47a233f06255b669890828f88eb9fe52e6

Final result
ALREADY MERGED - VERIFIED for status and application behavior.
129 tests / 13 files passed; 8 focused regressions passed.
npm ci, typecheck, lint and production build passed (all exit 0).
T01-T08 passed at 1440x1000, 375x812 and 320x740 viewports.
Booking fixtures and tracked working files were preserved.

Evidence limitations and manual follow-up
- PR #1 independent human approval is not recorded in retrieved GitHub evidence.
  Supply an existing review record or acknowledge the missing historical record.
- Two PR #2 inline threads remain marked unresolved despite author responses
  and a subsequent explicit approval. Optional manual thread cleanup remains.
- Stale issue references and an outdated red-before count remain in descriptions.
- npm ci reported 25 audit findings (2 low, 7 moderate, 13 high, 3 critical).
  Dependency triage is separate work; no dependency changes were made.
- No human pre-merge actions were performed by the assistant. These new checks
  were completed after the already-existing merges.

Directories
screenshots/ - 33 genuine application and public GitHub browser captures.
logs/ - raw command output, timings, exit codes, GitHub API records, browser
        assertions, runtime information and file-integrity evidence.
qa/ - internal Word PDF render, rendered page PNGs and lesson reference renders.

Key logs
command_results.json and npm_ci.txt / npm_test.txt / typecheck.txt / lint.txt /
build.txt / focused_regression.txt contain the FINAL supported-runtime results.
initial_* logs preserve sandbox failures; system_runtime_* logs preserve the
earlier successful run under unsupported system Node 24.13.1.
github_evidence.json contains read-only connector snapshots for both PRs,
both issues, conversations, submitted reviews and inline thread flags.
browser_results.json contains all 24 scenario checks and responsive assertions.
github_review_browser.txt records the separately successful approval capture.
final_integrity.json records original checkout state and protected-file hashes.
runtime_environment.json records Node 24.22.3 and the exact npm CLI path.
native_word_render.txt records successful native Word opening and PDF export.
docx_structure_check.json confirms original screenshot embedding by SHA-256.
final_validation.json records final structural and visual review checks.

Renderer note
The packaged render_docx.py could not find LibreOffice on Windows. The report
was instead opened read-only and exported using installed Microsoft Word,
then rasterized with bundled PDFium. All 28 final page PNGs were inspected.
No extra external tool was installed.

Reproduction helpers
run_checks.py - six requested npm commands against the isolated merged copy.
browser_check.cjs - desktop/mobile assertions and screenshot capture.
github_review_capture.cjs - independent approval screenshot capture.
check_integrity.py - compare archived files and protected fixture/manifests.
build_report.py - build the report from preserved evidence.
render_word.ps1 - read-only native Word opening and PDF export.

No application code, existing tests, fixtures, dependency manifests, lockfile,
or existing uncommitted local file was edited. No commit, push, deployment,
PR approval, merge, issue closure, email or other external message was sent.
