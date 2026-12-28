# Long Haul

Long-nose big rig on three wheelsets: a long bonnet, a sleeper cab, twin stacks, fuel tanks, a heavy bumper and a ribbed freight box.

![Long Haul](renders/longhaul-hero.png)

| | |
| --- | --- |
| Style | truck long-nose big rig |
| Size | 121.8 × 32.0 × 44.6 mm |
| Wheels | 14 mm dish by default, 3 one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 4 printed pieces: the body and 3 wheelsets. No screw, no glue |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked, not test-printed |

## Printing

- Body: flat on its underside, no supports, 15% lightning infill under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid.

PrusaSlicer 2.7.2 estimate for a Prusa MINI with input shaper (0.2 mm layers, PLA): body 127 min and 31.4 g, wheelsets together 44 min and 7.9 g.

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 121.8 × 32.0 × 40.8 | 1.60 mm | 1.85% | pass |
| wheelset | 3 | 14.0 × 14.0 × 30.7 | 2.82 mm | 1.64% | pass |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. Too long for loops and tight bends. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

Each clip is calculated to hold its axle against a straight pull of about 26 N in PLA and 14 N in PETG. A pull on one wheel levers the axle, so expect less. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Three wheelsets, so it is four prints: a body and three wheelsets. It is 122 mm long, and fits a 180 mm bed.
- The add-on socket is on the roof of the freight box. All three axles must sit level for all wheels to touch, which has not been test-printed.
- Body solids are modelled in 3DJ CAD: [`src/longhaul-shell.3dj.js`](src/longhaul-shell.3dj.js). [`src/longhaul.py`](src/longhaul.py) adds windows, lamps, arches and bearings. There is no STEP export yet.
- An original design. It carries no brand name, model name, logo or badge.
