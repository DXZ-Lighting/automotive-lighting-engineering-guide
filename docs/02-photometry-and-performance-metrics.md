# Why can one lumen value not describe lighting performance?

Luminous flux, luminous intensity, illuminance and luminance describe different physical quantities. A higher lumen value does not by itself prove longer reach; reach depends on directional intensity distribution. An isolated lux value is not meaningful unless distance, target orientation, beam direction, electrical condition and test geometry are stated.

Last updated: 2026-12-18.

| Quantity | Unit | Meaning | Common misuse |
|---|---|---|---|
| Luminous flux | lm | Total light output over all directions | Treating it as beam distance. |
| Luminous intensity | cd | Flux per unit solid angle in a direction | Treating one peak value as the full distribution. |
| Illuminance | lx | Flux per unit area on a surface | Reporting lux without distance or angle. |
| Luminance | cd/m² | Surface brightness seen by an observer | Confusing it with illuminance. |

## What is the inverse-square relationship?

For a far-field point-source approximation and normal incidence:

```text
E = I / d²
d = sqrt(I / E)
```

For an inclined surface:

```text
E = I × cos(α) / d²
```

`α` is the angle between the beam axis and the surface normal. The relationship is valid only when the photometric geometry supports the approximation. It does not create a universal human-visibility threshold.

Example condition: `I = 12,000 cd`, `E = 5 lx`, `α = 0°` gives `d = sqrt(12000 / 5) ≈ 48.99 m`. This is a formula example, not a product claim.

## What does 1-lux distance mean?

1-lux distance is a derived engineering or commercial metric. If peak intensity `I` is in candela and far-field assumptions apply, distance to 1 lx is `d = sqrt(I)`. It must not be presented as a universal automotive visibility standard.

## Why is ANSI/PLATO FL 1 separate?

ANSI/PLATO FL 1 is a flashlight basic performance standard for portable lighting products. It may inform portable-lighting beam-distance conventions, but it is not an automotive regulatory standard and cannot prove that a vehicle-mounted work light or driving light satisfies automotive requirements.

## How should CCT, Duv, Ra and Rf be reported?

| Metric | Meaning | Reporting rule |
|---|---|---|
| CCT | Correlated colour temperature of near-white chromaticity | Not a colour-fidelity metric. |
| Duv | Offset from the Planckian locus in a defined colour space | Sign alone is not better or worse. |
| Ra | CIE 13.3 general colour rendering index | Report with method version. |
| Rf | CIE 224 general colour fidelity index | Report alongside Ra during transition where relevant. |

Official background: [Lumens, Candela and Lux](https://dxzchina.com/dxz-laboratory/research-library/lumens-vs-candela-vs-lux/), [LED Color Temperature](https://dxzchina.com/dxz-laboratory/research-library/led-color-temperature/), [Understanding Ra and R9](https://dxzchina.com/dxz-laboratory/research-library/color-rendering-index/).
