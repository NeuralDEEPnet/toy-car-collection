# Big Block

Fifties show pickup on 30 mm wheels: a blown V8 through the hood, eight open headers, pontoon fenders, a chrome grille, flames and a braced roll bar.

![Big Block](renders/bigblock-hero.png)

| | |
| --- | --- |
| Style | monster show truck |
| Size | 97.3 × 67.0 × 65.9 mm |
| Wheels | 30 mm spoke by default, 2 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and 2 wheelsets. No screw, no glue |
| Ages | 3 and over. No roof socket: the sculpted top is complete as it is |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its frame, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid. They are 67 mm tall: use a brim if they wobble.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.20 mm STRUCTURAL profile, PLA): body 177 min and 39.2 g, wheelsets together 173 min and 37.5 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 97.3 × 49.0 × 54.9 | 1.50 mm | 3.79% | pass |
| wheelset | 2 | 30.0 × 30.0 × 67.0 | 3.60 mm | 0.32% | pass |

Each clip is calculated to hold its axle against a straight pull of about 36 N in PLA and 20 N in PETG. A pull on one of these big wheels levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).
