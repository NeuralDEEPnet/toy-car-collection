# Dart

Low seventies wedge with a long nose, pop-up lamp covers and full-width light strips. A retro wedge sports car in the collection's low-poly style.

| | |
| --- | --- |
| Style | retro |
| Size | 99.4 × 48 × 36.4 mm |
| Wheels | 20 mm five-spoke, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the 9 mm axle is nearly solid.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 50 min and 32.5 g, both wheelsets together about 1 h 03 min and 14.5 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/dart-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-23, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 99.4 × 47.4 × 31.0 | 1.60 mm | 2.42% | pass |
| wheelset | 2 | 20.0 × 20.0 × 48.0 | 2.40 mm | 0.00% | pass |

CAD assembly: 0.35 mm of clearance round the axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 40 N in PLA and 22 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin, cladding and bumpers) is modelled in 3DJ CAD: [`src/dart-shell.3dj.js`](src/dart-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/dart-shell.step`](exports/dart-shell.step). [`src/dart.py`](src/dart.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Below a sill line 3.6 mm above the underside the body leans in: 2.6 mm along the rockers and 2.8 mm under the nose and tail. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- A band of lower cladding 5 mm tall and 1.4 mm proud runs right round the car as rocker panels, a chin and a rear valance, and the arch flares grow out of it. The bumper bars float 3.4 mm above the underside on a shadow line over the chin, with their undersides leaning out at about 52° from the bed. Four vents are notched into the chin, open to the bed. These surfaces were picked from SketchMonkey concept sketches of the car.
- A wheelset is one piece, so a wheel cannot come off its axle, and a wheelset that is pulled out is too long to fit the small-parts cylinder. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again.
