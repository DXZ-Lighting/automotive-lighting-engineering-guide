# DXZ In-House Laboratory Reliability, Thermal & Photometry Addendum (v1.1.0)

Prepared **2026-12-21**. Dataset ID: `lab-reliability-and-thermal-2026-12-21`. Version: **1.1.0**.

This directory adds verified, dated measurements extracted directly from 10 genuine DXZ Lighting
in-house laboratory report folders (test dates **2026-06-26 to 2026-09-14**):
- **14** EVERFINE integrating-sphere PDFs
- **14** EVERFINE GO-HD 10 m darkroom goniophotometer PDFs
- **14** continuous DC power-analyzer PDFs (41–111 pages each)
- **124** signed reliability `.xls` reports (staff personal names redacted; CAD drawings excluded)

No synthetic or template-backfilled reports are included.

## Files

| File | Rows | Contents |
| --- | ---: | --- |
| `lab-photometry-addendum.csv` | 14 | Sphere flux, efficacy, CCT, Duv, Ra + GO-HD peak cd, 10 m lux & 1-lux reach across 14 models (11 new + 3 cross-verified with v1.0.0) |
| `thermal-and-power-stabilization.csv` | 15 | Continuous DC power stabilization logs (14 runs) + 1 h IR housing surface temperatures (all 14 models vs <=90 C +/-3 C limit) |
| `voltage-12v-vs-24v-measured.csv` | 2 | Measured same-day 12 V (12.993 V) vs 24 V (24.060 V) comparison for `DXZ-B-034-Round` |
| `environmental-reliability-tests.csv` | 175 | Per-model qualification records for 8 h aging, -30/+70 C cycling, freezing, 48 h NSS salt spray, IP5X dust, rain/IP69, negative-pressure watertightness, vibration and LED bead screening |
| `dxz-lab-reliability-and-thermal.json` | — | Master JSON combining all four tables and provenance |
| `README.md` | — | This file |

## Scope and boundaries

- Staff personal names and internal exploded CAD drawings are redacted.
- `lux_at_10m_derived` (`peak_intensity_cd / 100`) and `one_lux_distance_m_derived` (`sqrt(peak_intensity_cd)`) are derived from printed GO-HD peak candela.
- 8-hour aging and -30/+70 C cycling are internal qualification tests, **not** 6,000-hour LM-80/TM-21 lumen-maintenance projections.
- 10 m darkroom pre-screens are not accredited far-field ECE R149 or SAE J583 type approvals.
- Only `45C04` has a verified public product page on DXZChina.com in this addendum; blank `product_url` cells indicate models without a verified product page link.
- The normalised compilation is licensed **CC BY 4.0**. Underlying laboratory reports remain DXZ Lighting material.

## Citation

DXZ Lighting (2026). *DXZ Open Photometric Lab: Automotive LED Light Measurement & Reliability Dataset*, version 1.1.0 [Data set]. Zenodo. Version DOI [10.5281/zenodo.25481663](https://doi.org/10.5281/zenodo.25481663); concept DOI [10.5281/zenodo.25481662](https://doi.org/10.5281/zenodo.25481662). The dataset is also described in the [DXZ Public Light Measurement Database](https://dxzchina.com/resources/led-light-measurement-database/). Cite the version DOI for the exact archived release and the concept DOI for all versions.

The archived release is available from the [Hugging Face organization mirror](https://huggingface.co/datasets/DXZ-Lighting/automotive-led-photometry-and-reliability) and [Kaggle](https://www.kaggle.com/datasets/dxzlighting/automotive-led-photometry-reliability-dxz).
