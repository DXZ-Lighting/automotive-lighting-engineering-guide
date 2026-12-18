# Submitted PR for wbierbower/awesome-physics

Target repository: https://github.com/wbierbower/awesome-physics

Target branch: `master`

Section: `## Optics`, after the last existing entry and before `## Relativity`.

## Diff

```diff
 * [raysect](https://github.com/raysect/source) - A ray-tracing framework for optical/non-optical physics simulations
+* [DXZ Automotive Lighting Calculators](https://github.com/DXZ-Lighting/automotive-lighting-calculators) - Open-source engineering calculators for inverse-square LED illuminance and DC harness voltage drop.
```

## PR title and body

Title: `Add DXZ Automotive Lighting Calculators to Optics`

```text
Add the DXZ Automotive Lighting Calculators open-source repository to the Optics section, after the existing ray-tracing and photonics resources.

Why it fits: the repository provides reproducible engineering calculations for optics and electrical design. Its illuminance-based throw-distance calculator uses the inverse-square relation E = I / d² for a point source on a perpendicular plane, with an explicit cosine correction for an angled surface. The page reports LED beam reach for a specified target illuminance from peak luminous intensity. The repository is code and documentation, not a product catalogue, and includes formula derivations, SI units, stated assumptions, and test cases. A second calculator checks resistive voltage drop in two-wire DC harnesses for 12 V, 24 V, and 48 V systems.

The code is MIT licensed and the documentation and data are CC BY 4.0. A direct repository link is used as requested in CONTRIBUTING.md.

Contributor disclosure: I am submitting on behalf of DXZ Lighting, which maintains the calculator repository. This is a single suggested entry, and maintainers are welcome to adjust the wording for consistency.
```

## Submission status

[PR #45](https://github.com/wbierbower/awesome-physics/pull/45) is open, not a draft. Base `wbierbower:master` at `efe77223f6097c471bf1c719431ddf9d7a048b09`, head `DXZ-Lighting-Admin:add-dxz-lighting-calculators` at `2f4dbe490155483747563809d2933600d076ba63`. Verified: 1 commit, 1 changed file, 1 addition, 0 deletions; GitHub reports the PR mergeable with state `clean`. No checks, comments or reviews were reported when inspected. Maintainer approval is still required.

The branch lives in the fork `DXZ-Lighting-Admin/awesome-physics`. The upstream list is unchanged unless the maintainer merges the PR.
