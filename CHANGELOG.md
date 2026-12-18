# Changelog

All notable changes to this engineering guide are documented here.

## 0.2.0 - 2026-12-18

### Added

- `data/public-report-excerpts-2026-12-18/`: a versioned, typed JSON excerpt of selected values already public on the Off-Road Light Test Records and Repeat LED Measurements report pages. Includes 3 integrating-sphere records, 3 EVERFINE GO-HD records, 7 white-light repeat pairs, the source efficacy summary and 1 separately classified non-white pair.
- A data dictionary separating measured quantities from published analysis values, with source URLs, WP page IDs, capture date, raw-content SHA-256 and explicit method, configuration and batch-scope limits. The source page's `M-N-M3-T` label is preserved as published.
- Fixed-value transcription tests in `tests/test_public_report_excerpts.py` for key measurements, units, row counts, label orientation and missing-value handling. These are local repository tests, not new laboratory measurements or CI runs.

### Notes

- This is a snapshot of excerpts, not complete reports, raw laboratory files, charts or PDFs. No new measurement or additional statistics were produced. Repository data licensing does not relicense the original report assets. No tagged GitHub release is implied by this version entry.

## 0.1.0 - 2026-12-18

### Added

- Beam-pattern and optical-system guide with commercial-label vs regulatory-function boundary.
- Photometry and performance-metric guide based on distinct SI quantities.
- Electrical-system and wiring guide for 12 V, 24 V and 48 V DC contexts.
- IP and environmental durability guide with test-boundary matrix.
- Regulations and standards map for UNECE, US FMVSS/SAE and Canada context.
- OEM/ODM validation workflow and evidence checklist.
- Redacted test-record index and example datasets.
- Interlinks to the official DXZ Research Library and LED Work Light Selector.
- Third-party contribution opened after approval: [awesome_photonics PR #43](https://github.com/joamatab/awesome_photonics/pull/43), adding the calculators and this engineering guide under "other links".
- Second third-party contribution: [awesome-electronic-engineering PR #26](https://github.com/SergioGasquez/awesome-electronic-engineering/pull/26), adding the calculators under "Others".
- Third third-party contribution: [awesome-open-hardware PR #64](https://github.com/delftopenhardware/awesome-open-hardware/pull/64), adding the calculators under "Design Tools → Mechanical and Electrical".
- Fourth third-party contribution: [awesome-physics PR #45](https://github.com/wbierbower/awesome-physics/pull/45), adding the calculators to "Optics".
- Documented screening outcomes for 17 candidate lists in `third-party-pr-drafts/README.md`.
- Added repository validation scripts for documentation structure, local links, CSV shapes, and citation metadata, plus JavaScript tests for the accompanying calculator repository.
- Clarified that interlinks in `docs/07` are proposed rather than published, and corrected the README's repository contents.
- Corrected the photometry example table to separate inputs and expected outputs, express throw-distance outputs at their calculated precision, and state the selected calculation for each row.
- GitHub Actions is not yet active. The local working copy contains proposed workflow definitions, but they have not been committed: the current write credential cannot publish workflow files.
- The validator script and its self-tests described above are committed in this repository and were run locally with the results recorded in the DXZ GEO baseline report.

### Notes

- No confidential customer drawings, signed certificates or unapproved product measurements are included.
- Standards are summarized at scope level; current licensed text remains authoritative.
