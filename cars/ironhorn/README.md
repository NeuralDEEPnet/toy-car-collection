# Ironhorn

Armoured rhino monster truck on 30 mm wheels: two horns, bolted armour bands, a visor cab with a light bar, studs, stacks and a bull bar.

![Ironhorn](renders/ironhorn-hero.png)

| | |
| --- | --- |
| Style | monster rhino truck |
| Size | 102.3 × 67.0 × 65.2 mm |
| Wheels | 30 mm dish by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over. No roof socket: the sculpted top is complete as it is |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its frame, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid. They are 67 mm tall: use a brim if they wobble.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.20 mm STRUCTURAL profile, PLA): body 138 min and 31.9 g, wheelsets together 164 min and 36.3 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 102.3 × 49.1 × 54.2 | 1.60 mm | 3.30% | pass |
| wheelset | 2 | 30.0 × 30.0 × 67.0 | 5.19 mm | 1.03% | pass |

Each clip is calculated to hold its axle against a straight pull of about 36 N in PLA and 20 N in PETG. A pull on one of these big wheels levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).
