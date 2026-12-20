# Dart

Low seventies wedge with a long nose, pop-up lamp covers and full-width light strips. A retro wedge sports car in the collection's low-poly style.

| | |
| --- | --- |
| Style | retro |
| Size | 99.4 × 48 × 36.4 mm |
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

Verdict **pass** on 2026-12-20, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 99.4 × 47.4 × 31.0 | 2.58 mm | 1.83% | pass |
| wheelset | 2 | 20.0 × 20.0 × 48.0 | 2.40 mm | 0.00% | pass |
| baseplate | 1 | 89.6 × 34.5 × 6.9 | 2.40 mm | 0.00% | pass |

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin and bumpers) is modelled in 3DJ CAD: [`src/dart-shell.3dj.js`](src/dart-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/dart-shell.step`](exports/dart-shell.step). [`src/dart.py`](src/dart.py) adds the wheel arches, axle channels and details; every fit value comes from `shared/garage.py`.
- Below a sill line 3.6 mm above the underside the body leans in: 2.6 mm along the rockers and 2.8 mm under the nose and tail, bumpers included. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
