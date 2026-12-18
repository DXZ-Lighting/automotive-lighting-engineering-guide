# How do I check a 12 V, 24 V or 48 V DC lighting circuit?

DC lighting compatibility depends on nominal system voltage, product operating range, test voltage, actual load current, conductor resistance and protection topology. A wide-voltage marking such as `9–32 V DC` establishes a manufacturer-declared input range; it does not prove constant power, constant luminous output or immunity to load dump and reverse polarity.

Last updated: 2026-12-18.

## What values can be derived?

At a defined operating point:

```text
P = V × I
I = P / V
ΔV = I × R
R = ρ(T) × L_total / A
```

`L_total` is the out-and-back conductor length. Total loaded-circuit resistance can include positive conductor, return path, fuse, contacts, crimps, connectors and ground bonds. Battery-terminal voltage need not equal lamp-terminal voltage under load.

Example condition: 46 W lamp, 12 V supply, 5 m one-way length, 2.5 mm² copper at 20 °C:

```text
I = 46 / 12 = 3.83 A
R = 0.01724 × 10 / 2.5 = 0.06896 Ω
ΔV = 3.83 × 0.06896 = 0.264 V
```

This is a formula example, not a wiring recommendation.

## Which distinctions are mandatory?

| Term | Meaning | Do not infer |
|---|---|---|
| Nominal voltage | System class such as 12 V or 24 V | Actual terminal voltage under load. |
| Operating range | Manufacturer-declared continuous input range | Constant power or constant output across range. |
| Test voltage | Voltage used in a defined test | Universal field voltage. |
| PWM duty cycle | `D = tON / T` | Lamp compatibility from DC input range alone. |

## What standards context is verified?

| Topic | Standard context in the DXZ master record | Boundary |
|---|---|---|
| Road-vehicle electrical loads | ISO 16750-2:2023 | Road vehicles; EMC outside scope; not motorcycles/mopeds. |
| Cable vocabulary and design | ISO 19642-1:2023 | Select applicable dimensional/product part separately. |
| Cable test methods | ISO 19642-2:2023 | Does not provide a universal ampacity chart. |
| Blade fuse links | ISO 8820-3:2026 | Applies to defined blade fuse types in scope. |
| Connectors | ISO 8092-2:2023 | Does not infer IP rating by itself. |
| High-side switching | ISO 10483-1:2004 | Architecture concept only. |

## Electrical troubleshooting checklist

1. Measure supply voltage at the lamp connector under load.
2. Measure current in the actual operating mode.
3. Check positive and return path resistance separately.
4. Inspect fuse, relay, connector, crimp and ground bond.
5. Confirm whether PWM or electronic switching is present.
6. Compare measured values with the product's declared operating range.
7. Do not infer conductor size from wattage alone.

Official calculator: [LED Work Light Selector](https://dxzchina.com/resources/led-work-light-selector/).
