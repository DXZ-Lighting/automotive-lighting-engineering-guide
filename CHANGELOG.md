# Changelog

All notable changes to this engineering guide are documented here.

## 2026-12-24

- Updated `dataset-schema.json` and `dxz-public-light-measurements-jsonld.json` so `identifier` uses the permanent Zenodo **concept DOI** (`https://doi.org/10.5281/zenodo.25481662`), added `Organization` `@id` linkage (`https://dxzchina.com/#organization`), expanded v1.1.0 keywords, and synced `CITATION.cff` (`version: 1.1.0`, concept DOI in `preferred-citation`) and `.zenodo.json` (`related_identifiers` for Hugging Face and Kaggle). Metadata only; no measurement CSVs changed and no new release/tag was created.

## 2026-12-21

- Recorded the final Zenodo archive identifiers in the citation metadata, guide README, dataset READMEs and Dataset JSON-LD. The published version DOI is `10.5281/zenodo.25481663` (archived GitHub release v1.1.2, data version 1.1.0); the concept DOI is `10.5281/zenodo.25481662`. Added the Hugging Face organization mirror and Kaggle dataset as public locations for the released data. This is a metadata and documentation backfill; the measurement CSVs and data version 1.1.0 are unchanged.
- **v1.1.0 genuine laboratory addendum** (`data/lab-reliability-and-thermal-2026-12-21/`): extracted from 10 genuine, signed DXZ laboratory report folders (2026-06-26 to 2026-09-14) with 14 EVERFINE integrating-sphere PDFs, 14 EVERFINE GO-HD PDFs, 14 continuous DC power-analyzer PDFs and 124 signed reliability `.xls` reports (staff names redacted; CAD drawings excluded). Adds 11 new Tier-A models (+3 cross-verified with v1.0.0), 15 thermal/power rows, a measured 12 V vs 24 V comparison (`DXZ-B-034-Round`), and 175 environmental/aging/ingress qualification rows.
- Bumped `dataset-schema.json` and `dxz-public-light-measurements-jsonld.json` to **version 1.1.0** with **22 distributions** across both snapshot directories.
- Added `tests/test_lab_reliability_v11.py` and updated `tests/test_public_measurements.py` / `tests/test_public_downloads.py`.
- Canonicalise `dataset-schema.json` and `dxz-public-light-measurements-jsonld.json` across both snapshot directories to the 17-distribution schema (16 files under `data/public-light-measurements-2026-12-19/` plus `data/published-current.csv`), matching the live database page and WordPress plugin.
- Add `photometric-records-lab.csv` (20 rows), `photometric-records-blog.csv` (34 rows) and the `../published-current.csv` companion link to the dataset `README.md`.
- Update `tests/test_public_measurements.py` and `tests/test_public_downloads.py` to assert 17 distributions and byte-identical mirrors.
- Restore Dataset distribution paths with a byte-identical compatibility directory and a regression test.
- Add a sourced current table, project worksheets and calculation examples. The December 19 measurement snapshot is unchanged.

## 0.3.0 - 2026-12-19

### Added

- `data/public-light-measurements-2026-12-19/`: a versioned, machine-readable normalisation of measurements already public on DXZ laboratory pages and DXZ guide tables. It contains 17 files: 12 CSV tables, a master JSON record, a JSON Schema, a schema.org `Dataset` object, its JSON-LD wrapper and a README. Headline figures are 55 product models in the inventory, 46 distinct models with photometric rows, 54 photometric records (20 laboratory + 34 guide table), 39 counted measured-class products, 6 weak conditional rows, 8 archive-only models, 3 power-analyzer summaries, 3 beam maps, 8 repeat pairs, 11 CCT groups, 99 archive statistics, 8 ANSI reference rows, 11 explicit estimates and 13 conflict notes.
- `docs/08-public-measurement-database.md`: the methods, evidence-tier, derived-value and gap boundary for the database.
- `tests/test_public_measurements.py`: fixed counts, header order, CSV-to-JSON round-trip, schema/JSON-LD equality, source and distribution checks, archive band sums and dirty-token checks for the published dataset.
- A README entry point to the official DXZ tools and public laboratory records: the Resources hub, Throw Distance and DC Voltage Drop Calculator, LED Work Light Selector, DXZ Laboratory, Research Library, Off-Road Light Test Records, Repeat LED Measurements and EVERFINE GO-HD methodology. These are official destinations; the repository remains the methods and scope layer.
- Twelve official DXZChina.com public pages now link to specific repository methods, checklists, indexes or structured excerpts. The checked backlinks and their reader tasks are recorded in `docs/07-geo-integration-and-boundaries.md`.

### Changed

- The README maintenance date is now 2026-12-19, and the GEO status now points to the published-link record rather than treating every website-to-guide link as merely proposed.
- `docs/07-geo-integration-and-boundaries.md` now distinguishes anonymous public-HTML checks made on 2026-12-19 from unverified proposals and unavailable datasets. The selector FAQ page was not edited or newly verified for direct guide-doc links in this update.
- README and `data/README.md` now point to the 2026-12-19 database with its actual counts instead of the earlier 30-model wording. `CITATION.cff` is now version 0.3.0 and cites the database in its preferred-citation notes.
- `scripts/check_repository.py` now requires `docs/08-public-measurement-database.md` as a referenced file.

### Notes

- No new measurement was made. The database normalises values that DXZ had already published; derived values carry a labelled basis, and secondary-source values are not merged into the primary photometric table. The earlier 2026-12-18 excerpt snapshot is unchanged.
- Verification was by anonymous HTTP GET and HTML inspection, not a visual browser review or a claim of indexing. The checklist, worksheet and evidence-matrix links remain general planning aids, not signed acceptance records or measured forklift/excavator data.
- There is no measured 24 V sphere or GO-HD record on the public site. The 11 values in `estimated-values.csv` are explicitly labelled estimates, and the analyzer summaries have no test dates or raw logs. No tagged GitHub release is implied by this version entry.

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
