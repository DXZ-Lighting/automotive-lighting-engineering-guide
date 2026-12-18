# How should beam pattern be described without confusing marketing with regulation?

Beam pattern description must separate three layers: regulatory lamp function, optical distribution characteristic and commercial product label. A commercial `Spot`, `Flood`, `Combo` or `Scene` label describes a product-specific distribution style; it does not prove compliance with a regulated function. A regulatory function such as passing beam, driving beam or front fog lamp must be evaluated against the applicable photometric distribution and installation requirements.

Last updated: 2026-12-18.

## What are the three layers?

| Layer | Example | What it proves | What it does not prove |
|---|---|---|---|
| Regulatory function | Passing beam, driving beam, front fog lamp | Conformance claim under a named regulation or standard when tested and documented | Compliance from a product name, beam photo or cutoff shape |
| Optical distribution | Spot-like peak, flood-like spread, asymmetric scene distribution | Directional behavior under a stated measurement geometry | Legal function or universal angle category |
| Commercial label | Spot, Flood, Combo, Pencil, Driving Pattern | Manufacturer's product naming convention | Standardized numerical angle across brands |

Canonical rule: a visible cutoff can be an optical feature of a passing-beam system, but the cutoff alone does not prove regulatory compliance. Conversely, a lamp sold as a driving light is not automatically a compliant driving-beam function.

## How are commercial labels used safely?

Commercial labels are useful for first-pass selection, but they need measured evidence. A spot-like distribution concentrates intensity into a narrower solid angle and can increase center distance; a flood-like distribution spreads flux over a wider area and usually reduces peak intensity at the same total flux. The terms do not define universal numerical boundaries.

Example condition: a centered beam with full width `w = 20 m` at distance `d = 10 m` has an approximate horizontal angle `θ = 2 × atan(w / (2d)) = 90°`. The same lamp measured at 20 m would produce a 40 m width if the beam angle stayed constant. This is geometry, not a product specification.

## What standards relationship is verified?

| Function or label | Verified relationship | Boundary |
|---|---|---|
| Passing / lower beam | UN R149 covers road-illumination devices with defined photometric distributions | A generic flood or spot label is not sufficient. |
| Driving / upper beam | UN R149 and FMVSS 108 contexts use defined distributions | Not interchangeable with `Driving Pattern` marketing. |
| Auxiliary high beam | SAE J581; 49 CFR 393.24 references SAE J581 for auxiliary driving lamps | Check the exact legal incorporation and vehicle context. |
| Front fog lamp | SAE J583; UN R149 includes front fog lamps in road-illumination scope | A `fog` label on an auxiliary lamp does not prove compliance. |
| Adaptive driving beam | FMVSS 108 and UN R149 contain functional definitions | Matrix LED is one architecture, not the definition. |
| Work lamp | Check current adopted R48 text and national operating law | Historical claims that R48 already defines work lamps must not be reused without verification. |

## What evidence is needed before a selection claim?

1. Identify the user task and target area.
2. Define the required visual target and distance.
3. Select a distribution requirement from measured data.
4. Confirm electrical and mounting constraints.
5. Only then shortlist a product or commercial label.

Official interactive page: [LED Work Light Selector](https://dxzchina.com/resources/led-work-light-selector/). Official methodology: [Goniophotometer Testing](https://dxzchina.com/dxz-laboratory/research-library/goniophotometer-testing/).
