# DXZ Public Light Measurement Database

Snapshot prepared 2026-12-19. Dataset ID: `dxz-public-light-measurements-2026-12-19`. Version: 1.0.0.

This directory normalises measurements that DXZ Lighting had already published on its
public website into stable, machine-readable CSV and JSON files. No new laboratory
measurement was made for this dataset. Every value keeps a public source identifier,
a source URL and a page-modified timestamp so that it can be traced back to the original
page. Values that were derived rather than printed are labelled as such.

## Headline numbers

- **55** product models in the inventory; **46** distinct models have at least one master photometric row.
- **54** master photometric records: **20** laboratory report rows and **34** guide-table rows.
- **39** measured-class products are counted as strong; **6** weak conditional rows are not counted.
- **8** archive-only models, **1** laboratory-report model only (BF3-A6), **1** excluded ambiguous variant (RS1C).
- **3** power-analyzer summaries, **3** beam-map summaries, **8** archive report pairs, **11** CCT groups,
  **99** archive statistics, **8** ANSI reference rows, **11** published estimates and **13** conflict notes.

## Files

| File | Rows |
| --- | ---: |
| `products.csv` | 55 |
| `photometric-records.csv` | 54 |
| `photometric-records-lab.csv` | 20 |
| `photometric-records-blog.csv` | 34 |
| `power-analyzer-records.csv` | 3 |
| `beam-map-summary.csv` | 3 |
| `repeat-pairs.csv` | 8 |
| `archive-cct-groups.csv` | 11 |
| `archive-statistics.csv` | 99 |
| `ansi-cct-reference.csv` | 8 |
| `estimated-values.csv` | 11 |
| `conflicts.csv` | 13 |
| `dxz-public-light-measurements.json` | master record with all tables and provenance |
| `dxz-public-light-measurements.schema.json` | JSON Schema (draft-07) for the master record |
| `dataset-schema.json` | schema.org Dataset metadata |
| `dxz-public-light-measurements-jsonld.json` | JSON-LD wrapper for `dataset-schema.json` |
| `README.md` | this file |

The two split photometric files are exact partitions of `photometric-records.csv` by
`source_type`. Concatenating them reproduces the master file.

Companion current-draw summary: [`../published-current.csv`](../published-current.csv)
(32 readings across 29 models, combining the 31 current-bearing rows from this snapshot
with one 20C01 bench reading from the wiring guide).

## Evidence tiers and inclusion status

| Tier | Meaning |
| --- | --- |
| `A_inhouse_laboratory_report` | DXZ laboratory report page with sphere or GO-HD data |
| `B1_official_guide_explicit_measured` | DXZ guide table with explicitly measured columns |
| `B2_official_guide_mixed_wording` | Mixed measured and catalogue wording; secondary only |
| `C_weak_official_guide_lumens_only` / `C_weak_official_guide_flux_measured_only` | Weak evidence; not counted among the 39 |
| `archive_aggregate_only_no_per_sku_photometric_row` | Archive aggregate only; no master photometric row |

`inclusion_status` in `products.csv` is `measured_included`, `weak_conditional_not_counted_strong`,
`archive_only`, `lab_report_model_only` or `excluded_variant_not_identifiable`. The 39 counted
models are the `measured_included` rows; the other statuses are published but not added to that count.

## Derived values and method boundaries

- `lux_at_10m` is marked `measured` when the source prints it, and `source_derived (peak cd / 100)`
  when it is the inverse-square derivation from peak candela at 10 m.
- `one_lux_distance_m` is either a printed 1-lux test point or derived as `sqrt(peak cd)`. Both are labelled.
- `virtual_25m_screen_peak_lux` is a value on a virtual screen printed by a GO-HD report. It is not a
  direct 25 m field measurement.
- GO-HD partial scans cover vertical -10...+5 deg and horizontal -30...+30 deg in 5 deg steps. They do
  not describe a full angular distribution, and a 10 m darkroom pre-screen is not an accredited
  far-field ECE R149 or SAE J583 homologation test.
- Sphere and GO-HD rows for the same model are separate tests. They are not merged and not averaged.

## Conflicts and gaps

`conflicts.csv` carries 13 notes. C-01 to C-06 and C-08 are primary-selected-over-secondary cases,
C-07 is a method difference, C-09 is label rounding, C-10 is a weak identity match, C-11 is an
excluded ambiguous variant, C-12 is an uncertain-provenance secondary source and C-13 is a gap.

No per-SKU measured 24 V sphere or GO-HD record was found on the public site. `estimated-values.csv`
publishes 11 explicitly labelled estimates (EST-01 to EST-11); none is counted as a measurement.
Analyzer summaries exist for only three models, have no test dates, and no raw analyzer log was
located in the public snapshot (`log_published=false`). There are no per-model temperature-rise,
lumen-depreciation, environmental or batch datasets. The 4, 6 and 8 count in the source CCT archive
for reports below and above the Planckian locus sums to 164 while the stated n is 165; the raw
inconsistency is reproduced with a note rather than adjusted.

## Licence and citation

The normalised compilation is licensed CC BY 4.0. The licence covers the arrangement and
normalisation only; the underlying reports and product pages remain DXZ Lighting material.

DXZ Lighting (2026). *DXZ Public Light Measurement Database*, version 1.0.0. https://dxzchina.com/resources/led-light-measurement-database/. This snapshot is included in the archived v1.1.0 dataset release.

The archived release is deposited on Zenodo as *DXZ Open Photometric Lab: Automotive LED Light Measurement & Reliability Dataset*, version 1.1.0: version DOI [10.5281/zenodo.25481663](https://doi.org/10.5281/zenodo.25481663), concept DOI [10.5281/zenodo.25481662](https://doi.org/10.5281/zenodo.25481662). Cite the version DOI for that exact archive and the concept DOI for all versions. The same released data are available from [Hugging Face](https://huggingface.co/datasets/DXZ-Lighting/automotive-led-photometry-and-reliability) and [Kaggle](https://www.kaggle.com/datasets/dxzlighting/automotive-led-photometry-reliability-dxz).

## Quick start

```python
import csv, json
from pathlib import Path
root = Path('data/public-light-measurements-2026-12-19')
with (root / 'photometric-records.csv').open(encoding='utf-8', newline='') as fh:
    rows = list(csv.DictReader(fh))
master = json.loads((root / 'dxz-public-light-measurements.json').read_text(encoding='utf-8'))
print(master['counts'])
```

## Links

- Database page: https://dxzchina.com/resources/led-light-measurement-database/
- Source repository: https://github.com/DXZ-Lighting/automotive-lighting-engineering-guide
- Archived release (version DOI): https://doi.org/10.5281/zenodo.25481663
- Hugging Face mirror: https://huggingface.co/datasets/DXZ-Lighting/automotive-led-photometry-and-reliability
- Kaggle mirror: https://www.kaggle.com/datasets/dxzlighting/automotive-led-photometry-reliability-dxz
- Licence: https://creativecommons.org/licenses/by/4.0/
