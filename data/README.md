# Data directory

This directory contains redacted indexes, formula examples, a structured excerpt of selected values already published in two [DXZ public reports](public-report-excerpts-2026-12-18/README.md), and the [DXZ public light measurement database](public-light-measurements-2026-12-19/README.md). It does not contain confidential customer drawings, signed certificates, unapproved product measurements, raw customer-specific test files or complete laboratory reports.

## Files

- `test-record-index.csv`: model-level index of internal laboratory record families, not published measurements.
- `photometry-example-data.csv`: reproducible throw-distance, beam-angle, and beam-width formula examples with stated conditions. `calculation` identifies the formula; input and expected-output columns are separate.
- `oem-odm-evidence-matrix.csv`: evidence classes used in validation planning.
- `public-report-excerpts-2026-12-18/dxz-public-report-excerpts.json`: typed excerpts of 3 integrating-sphere records, 3 directional records and 7 repeat-report pairs from public DXZ report pages, with model/date/method conditions, scope limits and source-page hashes. The accompanying [data dictionary](public-report-excerpts-2026-12-18/README.md) separates actual public measurements from calculated examples and indexes.
- `public-light-measurements-2026-12-19/`: 17 files normalising already-public DXZ measurements into 12 CSV tables, a master JSON record, a JSON Schema, a schema.org `Dataset` object, its JSON-LD wrapper and a README. The inventory covers 55 models, 46 distinct models with photometric rows and 54 photometric records; see the [dataset README](public-light-measurements-2026-12-19/README.md) for counts, evidence tiers and gaps.

## Public rule

An index or formula-example row is not a published test report or product specification. Neither the structured excerpt nor the public measurement database is a new measurement or a complete report release. The repository data license on those datasets does not relicense the original reports, charts, images or PDFs. Before turning any numeric measurement into a product claim, check the model and dated method conditions, applicable configuration, and current source revision.
