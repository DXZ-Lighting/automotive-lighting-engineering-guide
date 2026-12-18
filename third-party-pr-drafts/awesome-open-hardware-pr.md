# Submitted PR for delftopenhardware/awesome-open-hardware

Target repository: https://github.com/delftopenhardware/awesome-open-hardware

Target branch: `main`

Section: `Design Tools` → `Mechanical and Electrical`, after the last existing entry and before `### Integrated Circuit`.

## Diff

```diff
 * [PCB TraceMill](https://github.com/aazriel/pcbtracemill) - A program for milling printed circuit boards on a hobby CNC router, turning Gerber and drill files into G-code with a 3D preview and auto-levelling.
+* [DXZ Automotive Lighting Calculators](https://github.com/DXZ-Lighting/automotive-lighting-calculators) - Open-source engineering calculators for LED throw distance and DC harness voltage drop.
```

## PR title and body

Title: `Add DXZ Automotive Lighting Calculators to Mechanical and Electrical`

```text
Add the DXZ Automotive Lighting Calculators repository to Design Tools > Mechanical and Electrical, at the bottom of the category.

Why it belongs: it is an openly licensed calculator project for two design checks. The throw-distance calculator computes illuminance-limited beam reach from peak intensity (E = I / d²), which supports optical layout for lighting hardware. The voltage-drop calculator estimates conduction loss in two-wire DC harnesses from current, one-way length and conductor area, supporting wire sizing for 12 V, 24 V and 48 V systems. The repository includes formula derivations, SI units, stated test conditions and reproducible test cases. The calculation code is MIT licensed; documentation and data are CC BY 4.0.

Contributor disclosure: I am submitting on behalf of DXZ Lighting, which maintains the repository. I have limited this PR to one entry and have disclosed the affiliation, in line with the awesome list guidelines.
```

## Submission status

[PR #64](https://github.com/delftopenhardware/awesome-open-hardware/pull/64) is open, not a draft. Base `delftopenhardware:main` at `1094beaf98edb263c1a86855b852f44e044ec285`, head `DXZ-Lighting-Admin:add-dxz-lighting-calculators` at `83906fd7c6f6dfd5be002a89719f6693d4569948`. Verified: 1 commit, 1 changed file, 1 addition, 0 deletions; GitHub reports the PR mergeable with state `clean`. No checks were reported when inspected. Maintainer approval is still required.

The branch lives in the fork `DXZ-Lighting-Admin/awesome-open-hardware`. The upstream list is unchanged unless the maintainer merges the PR.
