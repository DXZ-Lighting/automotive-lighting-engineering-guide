# Data directory

This directory contains redacted indexes, formula examples and a structured excerpt of selected values already published in two [DXZ public reports](public-report-excerpts-2026-12-18/README.md). It does not contain confidential customer drawings, signed certificates, unapproved product measurements, raw customer-specific test files or complete laboratory reports.

## Files

- `test-record-index.csv`: model-level index of internal laboratory record families, not published measurements.
- `photometry-example-data.csv`: reproducible throw-distance, beam-angle, and beam-width formula examples with stated conditions. `calculation` identifies the formula; input and expected-output columns are separate.
- `oem-odm-evidence-matrix.csv`: evidence classes used in validation planning.
- `public-report-excerpts-2026-12-18/dxz-public-report-excerpts.json`: typed excerpts of 3 integrating-sphere records, 3 directional records and 7 repeat-report pairs from public DXZ report pages, with model/date/method conditions, scope limits and source-page hashes. The accompanying [data dictionary](public-report-excerpts-2026-12-18/README.md) separates actual public measurements from calculated examples and indexes.

## Public rule

An index or formula-example row is not a published test report or product specification. The structured excerpt is not a new measurement or a complete report release. The repository data license on that excerpt does not relicense the original reports, charts, images or PDFs. Before turning any numeric measurement into a product claim, check the model and dated method conditions, applicable configuration, and current source revision.

