# Hexa

Tall angular rover on 26 mm hex-dish wheels with a roof pod and quad lamps. A cyber rover in the collection's low-poly style.

| | |
| --- | --- |
| Style | cyber |
| Size | 96 × 52 × 51.7 mm |
| Wheels | 26 mm hex-dish, captive one-piece wheelsets from [`shared/`](../../shared/) |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/hexa-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-18, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 97.5 × 51.4 × 39.8 | 1.00 mm | 1.60% | pass |
| wheelset | 2 | 26.0 × 26.0 × 52.0 | 2.34 mm | 0.00% | pass |
| baseplate | 1 | 92.5 × 42.0 × 6.9 | 1.90 mm | 0.00% | pass |

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/hexa.py`](src/hexa.py); every fit value comes from `shared/garage.py`.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
