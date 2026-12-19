# Dart

Low seventies wedge with a long nose, pop-up lamp covers and full-width light strips. A retro wedge sports car in the collection's low-poly style.

| | |
| --- | --- |
| Style | retro |
| Size | 96 × 48 × 39.9 mm |
| Wheels | 20 mm five-spoke, captive one-piece wheelsets from [`shared/`](../../shared/) |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/dart-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-18, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 99.4 × 47.4 × 31.0 | 1.00 mm | 1.78% | pass |
| wheelset | 2 | 20.0 × 20.0 × 48.0 | 2.40 mm | 0.00% | pass |
| baseplate | 1 | 94.4 × 38.0 × 6.9 | 1.90 mm | 0.00% | pass |

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/dart.py`](src/dart.py); every fit value comes from `shared/garage.py`.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
