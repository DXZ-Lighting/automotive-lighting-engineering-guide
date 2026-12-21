# What does the DXZ public light measurement database actually contain?

The [DXZ public light measurement database](../data/public-light-measurements-2026-12-19/README.md) is a normalised, machine-readable copy of measurements that DXZ Lighting had already published on its own laboratory pages and guide tables. It is a structured pointer to public evidence, not a new test programme and not a product specification.

Last updated: 2026-12-19.

## How is the database built?

A 2026-12-19 snapshot of the public DXZ laboratory result pages and DXZ guide tables was read anonymously. Each table was normalised into a fixed header, given a stable row identifier, and linked to a public source identifier, source URL and page-modified timestamp. Product identifiers were cross-checked against a same-day snapshot of DXZ store product pages. No device was tested for this dataset.

The result is 17 files in `data/public-light-measurements-2026-12-19/`: 12 CSV tables, a master JSON record, a JSON Schema, a schema.org `Dataset` object, its JSON-LD wrapper and a README. The same JSON-LD is emitted by the official website page from the plugin's bundled copy of `dataset-schema.json`.

| Figure | Count | Meaning |
|---|---:|---|
| Product inventory | 55 | Model identifiers collected from the public sources |
| Distinct master models | 46 | Models with at least one photometric row |
| Photometric records | 54 | 20 laboratory report rows + 34 guide-table rows |
| Counted measured-class products | 39 | `inclusion_status = measured_included` |
| Weak conditional products | 6 | Published with a caveat, not counted among the 39 |
| Archive-only models | 8 | Archive aggregate or CCT group only |
| Lab-report model only | 1 | BF3-A6 report model with no verified product page |
| Excluded ambiguous variant | 1 | RS1C, identity not identifiable |
| Power-analyzer summaries | 3 | Prose summaries, no raw logs |
| Beam-map summaries | 3 | Plot boundaries, not visibility distances |
| Archive report pairs | 8 | Source-listed pairs, not back-to-back tests |
| Archive CCT groups | 11 | Grouped report observations |
| Archive statistics | 99 | Published statistics with stated populations |
| ANSI reference rows | 8 | Historical C78.377-2008 windows |
| Published estimates | 11 | Explicitly labelled, not measurements |
| Conflict notes | 13 | Source disagreements and documented gaps |

## What do the evidence tiers mean?

| Tier | Use |
|---|---|
| `A_inhouse_laboratory_report` | Laboratory result page with integrating-sphere or EVERFINE GO-HD data |
| `B1_official_guide_explicit_measured` | DXZ guide table with an explicitly measured column at the 13.2 V class |
| `B2_official_guide_mixed_wording` | Mixed measured and catalogue wording; secondary corroboration only |
| `C_weak_official_guide_lumens_only` / `C_weak_official_guide_flux_measured_only` | Weak evidence, not counted among the 39 |
| `archive_aggregate_only_no_per_sku_photometric_row` | Archive aggregate only, no per-SKU master photometric row |

`inclusion_status` is the counting rule. `measured_included` is the 39-product set. `weak_conditional_not_counted_strong`, `archive_only`, `lab_report_model_only` and `excluded_variant_not_identifiable` are published for context but are not added to that count. A model can have a product page and still be archive-only; a laboratory report model can have measured data and still have no verified product page.

## What is measured, derived and nominal?

| Column family | Meaning |
|---|---|
| `luminous_flux_lm`, `efficacy_lm_w` | Integrating-sphere flux and efficacy, printed or arithmetic from printed flux and power |
| `peak_intensity_cd` | Maximum luminous intensity from a darkroom or goniophotometer report |
| `lux_at_10m` with `lux_at_10m_basis` | `measured` when printed; `source_derived (peak cd / 100)` when calculated by inverse square at 10 m |
| `one_lux_distance_m` with `one_lux_distance_basis` | A printed 1-lux test point or derived as `sqrt(peak cd)`; both are labelled |
| `ground_plane_peak_lux` | Road-plane peak illuminance at H = 1.000 m from a GO-HD report |
| `virtual_25m_screen_peak_lux` | Peak illuminance on a virtual screen printed by the report, not a direct 25 m field test |
| `peak_lx_per_w` | Road-plane peak lux divided by measured power, where both are available |
| `catalog_theoretical_lumens_lm`, `catalog_one_lux_distance_m` | Catalogue figures, deliberately separate from measured or derived values |
| `power_w` with `power_basis` | `measured` or `not_reported`; rated watts remain in notes, not in the measured column |

A nominal title wattage is not a measured wattage. The 9R03 title says 105 W while its 4647 sphere and GO-HD runs print 109.0 W and 97.23 W; 20C02 prints 164.0 W measured against a 165 W nominal rating. Both are kept with their basis rather than silently reconciled.

## What methods and boundaries apply?

Guide-table rows are a 13.2 V class: the column heading states 13.2 V but an exact per-sample voltage is not printed. Laboratory rows identify the EVERFINE integrating sphere or the EVERFINE GO-HD goniophotometer in a 10.000 m darkroom. Sphere and GO-HD rows for the same model are separate tests: 45C04, for example, has a 40.72 W sphere run and a 32.69 W GO-HD run. They are not merged or averaged.

The GO-HD records use partial scans, typically vertical -10...+5 degrees and horizontal -30...+30 degrees in 5 degree steps, at H = 1.000 m with a 25.000 m virtual screen and a 10.000 m test distance. A partial scan does not describe a full angular distribution. A 10 m darkroom pre-screen is not an accredited far-field type approval under [ECE or SAE frameworks](05-regulations-and-standards-map.md). A virtual screen figure is not the same as a measurement made at a physical 25 m distance. See the [photometry and performance-metrics guide](02-photometry-and-performance-metrics.md) for the quantity definitions.

## How are conflicts and secondary sources handled?

`conflicts.csv` carries 13 notes. C-01 to C-06 and C-08 select a primary source over rounded or catalogue-aligned secondary figures without overwriting the primary. C-07 is a method difference between sphere and GO-HD, not a contradiction. C-09 is a source label consistent within rounding. C-10 is a weak identity match, C-11 an excluded ambiguous variant, C-12 an uncertain-provenance secondary source and C-13 a documented absence of measured data.

The 6306 guide column is labelled `Actual Lumens (Listed)` and several of its values differ from the primary laboratory pages. Four rows for baseline models are therefore published in `supplementary_blog_values` inside the master JSON, with medium/low descriptive confidence, and are never merged into `photometric-records.csv`. The `estimated-values.csv` rows are explicitly `source_estimated` for the same reason: they are source estimates, not measurements.

## What is not in the database?

- No measured 24 V sphere or GO-HD record was found on the public site. EST-01 to EST-11 are published estimates only.
- No per-model temperature-rise, lumen-depreciation, environmental or batch dataset is published.
- Only three power-analyzer prose summaries exist. They have no test dates, and no raw analyzer log was located; `log_published` is false for all three.
- Seven model identifiers in the 55-model inventory have no verified product page: 55C-T44F, LP-SY5, BF3-A6, M-T6-BS, M-T4-BS, M-T5-BS and M-N-M3-T.
- Archive pairs are two reports listed by the source, not a same-unit back-to-back test, a production-SPC study or a tolerance. The 50 K CCT selection rule is an analysis choice, not a quality limit.
- The ANSI C78.377-2008 rows are a historical reference window, not the current 2024 edition and not a full chromaticity-quadrangle conformance assessment.
- IP ratings, warranties and catalogue wattages are claims, not measurements in this dataset.

## How is the database cited and maintained?

The normalised compilation is CC BY 4.0. That licence covers the arrangement and normalisation only; the source reports and pages remain DXZ Lighting material. Cite the [guide repository](../README.md) for the normalisation and methods, and the [official database page](https://dxzchina.com/resources/led-light-measurement-database/) for the published tables. The dataset carries its own `citation` field and the master JSON records source URLs, modified timestamps, counts and a field dictionary.

The [dataset README](../data/public-light-measurements-2026-12-19/README.md) lists every file and its row count. Local tests in `tests/test_public_measurements.py` check counts, headers, CSV-to-JSON round-trips, schema and JSON-LD equality, archive band sums and the absence of internal build tokens. A refresh should keep the snapshot date explicit, re-derive the counts and rerun those tests rather than editing values in place.
