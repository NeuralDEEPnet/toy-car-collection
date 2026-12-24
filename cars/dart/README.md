# Dart

Low seventies wedge with a long nose, pop-up lamp covers and full-width light strips. A retro wedge sports car in the collection's low-poly style.

| | |
| --- | --- |
| Style | retro |
| Size | 71.6 × 34.5 × 26.2 mm, the size of a common die-cast car |
| Wheels | 14 mm five-spoke, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows, lights and stripes are 0.5 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 00 min and 16.4 g, both wheelsets together about 35 min and 6.2 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/dart-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-24, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 71.6 × 34.1 × 22.3 | 1.58 mm | 3.00% | pass |
| wheelset | 2 | 14.0 × 14.0 × 34.5 | 1.68 mm | 0.00% | pass |

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 28 N in PLA and 15 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin, cladding and bumpers) is modelled in 3DJ CAD: [`src/dart-shell.3dj.js`](src/dart-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/dart-shell.step`](exports/dart-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/dart.py`](src/dart.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Below a sill line 2.6 mm above the underside the body leans in: 1.9 mm along the rockers and 2 mm under the nose and tail. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- A band of lower cladding 3.6 mm tall and 1 mm proud runs right round the car as rocker panels, a chin and a rear valance, and the arch flares grow out of it. The bumper bars float 2.4 mm above the underside on a shadow line over the chin, with their undersides leaning out at about 52° from the bed. Four vents are notched into the chin, open to the bed. These surfaces were picked from SketchMonkey concept sketches of the car.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
