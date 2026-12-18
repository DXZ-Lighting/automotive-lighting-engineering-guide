# Public LED report excerpts, snapshot 2026-12-18

This directory contains a machine-readable, typed transcription of selected tables already published on two DXZ Research Library pages. It is an **excerpt**, not a release of complete reports, raw laboratory files, charts or images. No new measurement or additional statistical analysis was performed for this snapshot.

## Files and quick start

- [dxz-public-report-excerpts.json](dxz-public-report-excerpts.json) is the complete dataset: provenance, scope, three integrating-sphere records, three directional records, and seven repeat-report pairs.
- [tests/test_public_report_excerpts.py](../../tests/test_public_report_excerpts.py) checks the transcription shape, units, counts and source-hash metadata against fixed expected values. The hashes cover the source pages' `content.raw`, not this JSON file.

The JSON is UTF-8. Numeric measurements are numbers; units are encoded in field names. A missing or unreported measurement is not represented as zero. The snapshot does not include any inferred values.

## Sources

| Source ID | Public report page and citation | WP page | REST `modified` at capture |
|---|---|---:|---|
| `DXZ-LAB-OFFROAD-WP5138` | [Off-Road Light Test Records](https://dxzchina.com/dxz-laboratory/research-library/off-road-light-test-data/); cite DXZ Laboratory, report model, test method and test date, retaining electrical conditions. | 5138 | 2026-11-20T12:27:17 |
| `DXZ-LAB-REPEAT-WP4684` | [Repeat LED Measurements: Reading DXZ Report Pairs](https://dxzchina.com/dxz-laboratory/research-library/batch-consistency-test-data/). Source citation: DXZ Laboratory. Repeat Measurements in Selected DXZ LED Models: What the Reports Show. DXZ Lighting. | 4684 | 2026-11-25T09:53:37 |

The off-road page states Updated 2026-10-21. The repeat page shows Published 2026-09-14 and Updated 2026-10-21. These editorial dates are kept separate from the REST `modified` timestamps. The `content.raw` SHA-256 values identify the exact public-page body captured on 2026-12-18 through the authenticated WordPress REST API. `content.raw` is not the complete HTTP response.

## What is in each table

| JSON path | Records | Meaning and boundary |
|---|---|---|
| `off_road.integrating_sphere.records` | 3 | One dated result per model and test: luminous flux, electrical readings and recorded CCT. The source describes one lamp in the default main-light mode and usually leaves DRL off; confirm the configuration and condition before comparing a sample. Recorded chamber condition is 25.3 °C and 65.0% RH. These are April–March record dates, not the repeat-archive period. |
| `off_road.goniophotometer.records` | 3 | EVERFINE GO-HD maximum intensity (report page 4) and road-plane peak (page 1 map legend), with the matching test's electrical readings. Recorded condition is 25 °C and 65% RH. Keep this method, date and power separate from the sphere test: do not combine sphere lumens with GO-HD power to compute an efficacy the report does not state. Mount is 1.000 m; scans are vertical −10° to +5° and horizontal −30° to +30°, both 5° steps. These are partial scans. Display extent and contours belong to the beam map; extent is not a claimed driving visibility distance. |
| `repeat_measurements.archive_scope` | Counts and ranges | Publication summary: 179 reports, 165 white-light reports, 14 colored reports excluded from its statistics, 147 distinct white-light models and 7 repeat pairs chosen for discussion. The source analysis uses a ≤50 K CCT difference as a grouping choice, not a product quality release limit. Period 2026-03-10 to 2026-06-29; chamber 25.0–25.3 °C; supply 12.99–13.20 V. |
| `repeat_measurements.white_light_efficacy_summary_lm_per_w` | One summary | Source values for 165 white-light reports: minimum, median, mean, maximum, standard deviation and coefficient of variation. The source does not say whether the standard deviation is a sample or population statistic. This range describes different designs, not repeated reports on one model or batch capability. |
| `repeat_measurements.selected_white_light_pairs` | 3 | The source's selected pairs within the CCT selection rule. Preserve report 1/report 2 orientation and published gap percentage, mean and CCT difference. The gap is computed by the source from the difference divided by the pair mean. Only these seven model-level pairs are described; their individual report IDs, dates and full configurations are not stated on the page. |
| `repeat_measurements.other_white_light_pairs` | 4 | Pairs the source lists separately because recorded CCT moved by hundreds of kelvin. `Observation` and `Excluded` are source grouping labels, not product pass/fail verdicts. Causes are unresolved without sample and configuration records. |
| `repeat_measurements.non_white_pair` | 1 | PY35-1-Flood, a pair outside the white-light set: the 3435 K record is classified as amber. Keep it separate from white-light statistics. Recorded efficacy and color both differ; the page does not establish a cause. |

A repeated report is another dated result for the same model identifier; the source describes design/type-approval records and does not establish a production-shipment or same-unit back-to-back comparison. Neither the selected pairs nor this snapshot establishes a general batch tolerance, lifetime performance, an industry average, or future production conformity.

## Extract and cite with scope

```python
import json
from pathlib import Path
records = json.loads(Path("data/public-report-excerpts-2026-12-18/dxz-public-report-excerpts.json").read_text(encoding="utf-8"))
print(records["off_road"]["integrating_sphere"]["records"])
print(records["repeat_measurements"]["other_white_light_pairs"])
```

When quoting a measurement, include the model/date/method and electrical condition. For repeat pairs, cite the page and state that these are selected report pairs. The repository's data license covers this structured excerpt; it does not relicense the original reports, charts, images, PDFs or third-party marks. See [LICENSE](../../LICENSE).
