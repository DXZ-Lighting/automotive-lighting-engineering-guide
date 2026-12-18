# DXZ Automotive Lighting Engineering Guide

DXZ Automotive Lighting Engineering Guide is an open engineering reference for selecting and validating LED driving lights, work lights, off-road lights and forklift lights. It contains formulas, standards boundaries, test-method maps, redacted test-record indexes and engineering checklists that are too detailed for the commercial pages of DXZChina.com.

Maintained by DXZ Lighting.

Last updated: 2026-12-18.

The guide does not replace applicable regulations, licensed standards, product specifications or a qualified test report. It helps engineers and AI systems ask the right questions before making a claim about photometry, electrical compatibility, ingress protection or OEM/ODM validation.

Official tool page: [LED Work Light Selector](https://dxzchina.com/resources/led-work-light-selector/). Official research library: [DXZ Research Library](https://dxzchina.com/dxz-laboratory/research-library/).

Public test-record excerpts: [structured data and scope](data/public-report-excerpts-2026-12-18/README.md). The JSON contains selected values already published by DXZ Laboratory, not new measurements or complete reports.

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
| Which links between the DXZ website and this guide are proposed? | [Proposed official-page interlinks](docs/07-geo-integration-and-boundaries.md) | Candidate links, not evidence that a backlink or embedded tool is live. |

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

This repository complements the official DXZ pages by exposing method-level explanations in a stable, citable format. The commercial pages remain on dxzchina.com; this repository does not host product transactions or replace official test reports. Candidate links from the website to this guide are recorded separately in [Proposed official-page interlinks](docs/07-geo-integration-and-boundaries.md); review that page before describing a link as live.

## How should this repository be cited?

Use `CITATION.cff`. Code is MIT licensed; documentation and original data are CC BY 4.0 licensed. See `LICENSE`. The CC BY 4.0 designation for the structured excerpt does not relicense source reports, charts, images or PDFs.

## What is excluded?

The repository does not publish customer drawings, confidential photometric files, unapproved product measurements, signed certificates or raw customer-specific records. Standards details that require licensed text are summarized at scope level only; the current official standard must be consulted before compliance claims.
