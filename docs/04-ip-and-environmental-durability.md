# What does IP or environmental testing actually prove?

Ingress protection, condensation, pneumatic leak testing and climatic or mechanical durability are separate evidence classes. A pneumatic QC pass is not equivalent to an ISO 20653 water-ingress qualification, and a climatic test pass does not prove visible condensation will never occur in field use.

Last updated: 2026-12-18.

| Stress | Failure mechanism | Test family | Evidence boundary |
|---|---|---|---|
| Dust ingress | Contact contamination, optical surface contamination | ISO 20653:2023 | Enclosure protection under defined code and test setup. |
| Water ingress | Seal breach, capillary paths | ISO 20653:2023 | Code-specific water exposure; not a general leak proof. |
| Condensation | Internal surface below local dew point | ISO 16750-4:2023 climatic context | Separate phenomenon from liquid-water ingress. |
| Temperature/humidity | Material ageing, electronics drift | ISO 16750-4:2023 | Severity depends on mounting location. |
| Vibration/mechanical shock | Mount fatigue, connector loosening | ISO 16750-3:2023 | Profile depends on mounting location and platform. |
| Salt atmosphere | Corrosion of materials and interfaces | ISO 9227:2022 | Method only; duration and acceptance from product spec. |
| LED package flux/color maintenance | Light-source ageing | LM-80-21 / TM-21-21 | Does not prove complete lamp reliability. |

## Why are fixed IP numbers not copied here?

Detailed nozzle dimensions, flow rates, pressure values, durations, dust media and specimen motion depend on the licensed current standard and configuration. This guide records scope and evidence boundaries, not clause-level numbers that could become stale.

## What is the preferred engineering chain?

```text
Environmental stress → Physical exposure → Component response → Failure mechanism
→ Functional consequence → Test method → Evidence → Validity boundary
```

This chain prevents a test name from being treated as a generic quality badge.

## Field checklist

1. Identify mounting location and expected exposure.
2. Separate dust, water, condensation and chemical exposure.
3. Define the applicable standard version and product acceptance criteria.
4. Record test sample state, orientation and operating condition.
5. Record before/after photometric and electrical results.
6. State the evidence boundary in any public claim.

Official background: [In-House Testing Laboratory](https://dxzchina.com/dxz-laboratory/), [Off-Road Light Test Records](https://dxzchina.com/dxz-laboratory/research-library/off-road-light-test-data/).
