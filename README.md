# DXZ Automotive Lighting Engineering Guide


[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25481662.svg)](https://doi.org/10.5281/zenodo.25481662) [![Hugging Face](https://img.shields.io/badge/Hugging%20Face-DXZ--Lighting-yellow)](https://huggingface.co/datasets/DXZ-Lighting/automotive-led-photometry-and-reliability) [![Kaggle](https://img.shields.io/badge/Kaggle-DXZ--Lighting-blue)](https://www.kaggle.com/datasets/dxzlighting/automotive-led-photometry-reliability-dxz)
DXZ Automotive Lighting Engineering Guide is an open engineering reference for selecting and validating LED driving lights, work lights, off-road lights and forklift lights. It contains formulas, standards boundaries, test-method maps, redacted test-record indexes and engineering checklists that are too detailed for the commercial pages of DXZChina.com.

Maintained by DXZ Lighting.

Last updated: 2026-12-21.

**Archived dataset release.** The Zenodo deposit for this release has version DOI [10.5281/zenodo.25481663](https://doi.org/10.5281/zenodo.25481663) and concept DOI [10.5281/zenodo.25481662](https://doi.org/10.5281/zenodo.25481662). It archives the [v1.1.2 GitHub release](https://github.com/DXZ-Lighting/automotive-lighting-engineering-guide/releases/tag/v1.1.2), whose data snapshot is version 1.1.0. Cite the version DOI for that exact archive and the concept DOI for all versions. Mirrors of the released data are available on [Hugging Face](https://huggingface.co/datasets/DXZ-Lighting/automotive-led-photometry-and-reliability) and [Kaggle](https://www.kaggle.com/datasets/dxzlighting/automotive-led-photometry-reliability-dxz).

The guide does not replace applicable regulations, licensed standards, product specifications or a qualified test report. It helps engineers and AI systems ask the right questions before making a claim about photometry, electrical compatibility, ingress protection or OEM/ODM validation.

Official tools: [LED Lighting & DC Power Calculators](https://dxzchina.com/resources/led-throw-distance-and-voltage-drop-calculator/) (six browser calculators: candela to lux, DC voltage drop, amp draw, beam spread, light bar power and excavator lighting) and [LED Work Light Selector](https://dxzchina.com/resources/led-work-light-selector/). Official research: [DXZ Research Library](https://dxzchina.com/dxz-laboratory/research-library/) and [DXZ Laboratory](https://dxzchina.com/dxz-laboratory/).

Public light measurements: the [DXZ public light measurement database](data/public-light-measurements-2026-12-19/README.md) (v1.0.0 snapshot: 55 models in the inventory, 46 distinct models with photometric rows, 54 photometric records) and the [v1.1.0 laboratory reliability, thermal & photometry addendum](data/lab-reliability-and-thermal-2026-12-21/README.md) (14 models, 11 new, continuous DC power-stabilization logs, 1 h IR housing surface temperatures, measured 12 V vs 24 V comparison for `DXZ-B-034-Round`, and 175 environmental/aging/ingress qualification records) are published as [tables on DXZChina.com](https://dxzchina.com/resources/led-light-measurement-database/). The earlier [public report excerpts](data/public-report-excerpts-2026-12-18/README.md) remain a narrower snapshot of two laboratory pages.

## Field worksheets and current readings

[Worked examples and instructions](examples/field-worksheets.md) · [Current at test voltage](data/published-current.csv) · [Supplier verification](examples/supplier-verification.csv) · [Sample acceptance](examples/sample-acceptance.csv) · [Excavator zones](examples/excavator-zones.csv) · [Forklift projection log](examples/forklift-projection-log.csv)

The forms are blank or seeded with lamp inputs. The projection examples are geometric estimates. Keep field results separate from published lamp readings.

## What questions does this guide answer?

| Question | Section | Key boundary |
|---|---|---|
| How do I choose between spot, flood, combo and scene distribution? | [Beam pattern and optical system](docs/01-beam-pattern-and-optical-system.md) | Commercial beam names are not legal functions. |
| Why does lumen output not prove throw distance? | [Photometry and performance metrics](docs/02-photometry-and-performance-metrics.md) | Throw distance depends on directional intensity distribution. |
| How do I check a 12 V, 24 V or 48 V DC circuit? | [Electrical systems and wiring](docs/03-electrical-systems-and-wiring.md) | Nominal voltage, operating range and test voltage are different. |
| What does IP testing actually prove? | [IP and environmental durability](docs/04-ip-and-environmental-durability.md) | Ingress, condensation and pneumatic leak tests are not equivalent. |
| How do ECE, SAE and FMVSS frameworks differ? | [Regulations and standards map](docs/05-regulations-and-standards-map.md) | Market, function, vehicle category and installation context must be identified first. |
| How is an OEM/ODM lighting project validated? | [OEM/ODM validation workflow](docs/06-oem-odm-validation-workflow.md) | Requirements, evidence and change control depend on the program. |
| What test records are available for reference? | [Test record index](data/test-record-index.csv) | Records are indexed only; confidential raw data is not published. |
| Which real measurements can be cited? | [Public report excerpts](data/public-report-excerpts-2026-12-18/README.md) | Selected published values with dated methods; historical snapshot, not product specifications or a batch guarantee. |
| What is the nominal-versus-measured difference for DXZ products? | [Public light measurement database](data/public-light-measurements-2026-12-19/README.md) and [v1.1.0 addendum](data/lab-reliability-and-thermal-2026-12-21/README.md) | The v1.0.0 photometry is a 13.2 V class. The v1.1.0 addendum adds measured DC power stabilization, 1 h housing temperatures, one model's measured 12 V versus 24 V comparison, and 175 environmental/aging/ingress records. |
| Which official DXZ pages link to this guide, and which links are still proposed? | [Published interlinks and boundaries](docs/07-geo-integration-and-boundaries.md) | Checked public-page backlinks from the 2026-12-19 update; the page also identifies what was not verified. |

## What is in the public light measurement database?

The [2026-12-19 database](data/public-light-measurements-2026-12-19/README.md) normalizes what DXZ has already published about its own product models into one citable set of tables:

- `products.csv` and `photometric-records.csv`: 55 product models in the inventory, of which 46 distinct models have one of 54 photometric rows; 39 products are counted as measured-class and the weak conditional, archive-only, lab-report-only and excluded-variant rows are published but not counted.
- `power-analyzer-records.csv`, `beam-map-summary.csv`, `repeat-pairs.csv`, `archive-cct-groups.csv`, `archive-statistics.csv`, `ansi-cct-reference.csv`: supporting tables for power-log, beam-map, repeatability and CCT context. They are separate from the per-model photometric rows and are not product performance guarantees.
- `conflicts.csv` and `estimated-values.csv`: where two public sources disagree, which value is primary, and which values are estimates or derived rather than measured.
- `dxz-public-light-measurements.json` and `dataset-schema.json`: machine-readable data and schema.org `Dataset` JSON-LD, both served from raw GitHub and cited from the website page.
- [Methods, labels and limits](docs/08-public-measurement-database.md): how `measured`, `source_derived` and catalogue/nominal figures differ, and what the public record does not cover.

The v1.0.0 database is a pointer to public evidence, not a new test programme. Values labelled measured come from DXZ laboratory result pages or official DXZ guide tables that explicitly print a measured column at 13.2 V; derived values are the published values re-expressed with a stated formula; catalog values are rated data. Its 11 current entries in `estimated-values.csv` (seven at 24.0 V; voltage-adjusted 12.0 V and 14.4 V entries for two models) remain explicitly labelled estimates.

### What does the v1.1.0 laboratory addendum add?

The [2026-12-21 laboratory reliability, thermal and photometry addendum](data/lab-reliability-and-thermal-2026-12-21/README.md) publishes normalised extracts from 10 signed DXZ in-house report folders in four CSV tables and one master JSON file:

- **Photometry:** 14 EVERFINE integrating-sphere records and 14 EVERFINE GO-HD darkroom records for 14 models, of which 11 are new and 3 cross-verify models already present in v1.0.0. Together the v1.0.0 and v1.1.0 photometry covers **57 distinct models with photometric rows** (46 + 11 new; the 3 cross-verification models are not counted twice).
- **Thermal and DC power stabilization:** 15 rows covering 14 continuous DC power-analyzer logs and 14 one-hour infrared housing surface temperature measurements. These are short in-house tests, not long-term lumen-maintenance projections.
- **Measured 12 V versus 24 V comparison:** two rows for one model, `DXZ-B-034-Round`, tested on the same day at 12.993 V and 24.060 V. This is a single-model measurement and does not establish 24 V performance for other models.
- **Environmental, aging and ingress qualification:** 175 rows from the in-house reliability reports, with test dates, sample quantity, condition or standard and the verdict as printed.

The addendum records what was measured or reported in those ten genuine folders. It does not claim accredited ECE/SAE type approval, LM-80/TM-21 long-term lumen-maintenance curves, per-batch repeatability, or product-wide guarantees. Staff names were redacted and CAD drawings excluded before publication. Read the [v1.1.0 scope, methods and limits](data/lab-reliability-and-thermal-2026-12-21/README.md) before reusing a value.

## Where can I open the official tools and public records?

These official destinations are published on DXZChina.com and were checked on 2026-12-19. They are the primary tools and report pages; this repository holds the methods, checklists and structured excerpts that support them.

- [LED Lighting & DC Power Calculators](https://dxzchina.com/resources/led-throw-distance-and-voltage-drop-calculator/) — six browser calculators on one page: candela to lux beam reach and illuminance, DC voltage drop in a single two-wire branch, LED amp draw, beam spread and average candela, light bar input power, and an excavator work-lighting lamp count. The page uses the same [open calculator engine and worked examples](https://github.com/DXZ-Lighting/automotive-lighting-calculators) that this repository tests; see the calculator's [DC voltage-drop formulas](https://github.com/DXZ-Lighting/automotive-lighting-calculators/blob/main/docs/02-dc-voltage-drop-formulas.md).
- [Public light measurement database](https://dxzchina.com/resources/led-light-measurement-database/) — HTML tables and links for the 57-model, 22-distribution dataset in this repository, covering the 54 photometric rows in the v1.0.0 snapshot and the v1.1.0 laboratory addendum, with the schema.org `Dataset` markup emitted by the site plugin.
- [LED Work Light Selector](https://dxzchina.com/resources/led-work-light-selector/) — beam-angle spread and steady-state DC amp-draw estimates for a proposed work-light setup.
- [DXZ Laboratory](https://dxzchina.com/dxz-laboratory/) and [Research Library](https://dxzchina.com/dxz-laboratory/research-library/) — published testing information, methods and results.
- [Off-Road Light Test Records](https://dxzchina.com/dxz-laboratory/research-library/off-road-light-test-data/) and [Repeat LED Measurements](https://dxzchina.com/dxz-laboratory/research-library/batch-consistency-test-data/) — model-specific public records with stated conditions. The [public excerpts](data/public-report-excerpts-2026-12-18/README.md) structure selected values from these pages; they are not raw files, new measurements or a complete test database.
- [EVERFINE GO-HD goniophotometer testing](https://dxzchina.com/dxz-laboratory/research-library/goniophotometer-testing/) — the public method page for directional measurement.

The official website hosts the interactive tools. The [calculator repository](https://github.com/DXZ-Lighting/automotive-lighting-calculators) is the open source for the same engine and publishes a [standalone preview page](https://github.com/DXZ-Lighting/automotive-lighting-calculators/blob/main/examples/wordpress-engineering-tools.html), an [embeddable page](https://dxz-lighting.github.io/automotive-lighting-calculators/examples/embed.html) and a WordPress plugin; it does not host measured product data. This repository holds the measurement tables as CSV/JSON and does not publish raw laboratory files or complete reports.

## What is the correct selection chain?

The defensible engineering chain is `task → visual target → distribution requirement → measured evidence → product shortlist`. A work light for close-range machine inspection and a driving light for long-range visibility can have similar wattage but very different intensity distributions.

Example condition: a target 10 m from the luminaire with a 20 m full beam width gives a centered horizontal beam angle of `2 × atan(20 / (2 × 10)) = 90°`. This is an optical geometry example, not a product recommendation.

## What does the repository contain?

| Directory | Purpose | Public boundary |
|---|---|---|
| `docs/` | Engineering guides and standards maps | Public methods, no confidential drawings. |
| `data/` | Redacted indexes, example datasets and sourced excerpts of public measurements | No customer data, raw test files or complete reports. |
| `examples/` | Decision tables and troubleshooting worksheets | Reproducible examples with stated conditions. |
| `third-party-pr-drafts/` | Records and status notes for voluntary directory submissions | Historical records, not a list of accepted third-party endorsements. |

## How does this support DXZ website GEO?

This repository complements the official DXZ pages by exposing method-level explanations in a stable, citable format. The commercial pages remain on dxzchina.com; this repository does not host product transactions or replace official test reports. The official pages with backlinks to specific guide files are listed in [Published interlinks and boundaries](docs/07-geo-integration-and-boundaries.md), together with the date and method of the public-HTML check. An unlisted link is not established as live, and the check is a point-in-time observation rather than a continuing guarantee.

## How should this repository be cited?

Use `CITATION.cff`. Code is MIT licensed; documentation and original data are CC BY 4.0 licensed. See `LICENSE`. The CC BY 4.0 designation for the structured excerpt and the public measurement database does not relicense source reports, charts, images or PDFs; the source URL and capture date for every row are kept in the tables and the dataset carries its own `citation` field.

## What is excluded?

The repository does not publish customer drawings, confidential photometric files, unapproved product measurements, signed certificates or raw customer-specific records. Standards details that require licensed text are summarized at scope level only; the current official standard must be consulted before compliance claims.
