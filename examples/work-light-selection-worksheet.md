# Work light selection worksheet

## What is this worksheet for?

This worksheet turns a buyer question into an engineering requirement before product selection. It is a method example, not a DXZ product recommendation.

Last updated: 2026-12-18.

| Input | Required value | Why it matters |
|---|---|---|
| Task | Close inspection, area flood, long-range driving, forklift warning | Determines distribution priority. |
| Target distance | Metres from lamp to work plane | Needed for illuminance and beam-angle calculation. |
| Target width | Metres of coverage | Needed for beam-angle estimate. |
| Supply voltage | Measured voltage at connector under load | Determines electrical compatibility. |
| Mounting | Height, angle, vibration exposure, clearance | Determines beam aim and environmental profile. |
| Legal context | Market, vehicle category, lamp function | Determines whether a regulated function is involved. |

## Example condition

Task: close-range area lighting. Distance: 10 m. Target width: 20 m. Supply: 12 V measured at connector. Mounting: machine frame with vibration exposure.

Beam-angle estimate: `2 × atan(20 / (2 × 10)) = 90°`. This points toward a wide distribution, but the final selection still requires measured beam data, electrical current, mounting clearance and environmental evidence.

## Output format

Write the result as: `task → target size → distribution requirement → measured evidence → shortlist → installation check`. Do not write the result as a product claim without evidence.
