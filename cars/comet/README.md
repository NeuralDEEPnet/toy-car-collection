# Comet

Long hood, hood scoop, twin stripes and a fastback roof. Five-spoke wheels. A retro fastback coupe in the collection's low-poly style.

| | |
| --- | --- |
| Style | retro |
| Size | 101.1 × 48 × 38.6 mm |
| Wheels | 20 mm five-spoke, captive one-piece wheelsets from [`shared/`](../../shared/) |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/comet-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-20, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 101.1 × 47.4 × 33.2 | 2.60 mm | 1.75% | pass |
| wheelset | 2 | 20.0 × 20.0 × 48.0 | 2.40 mm | 0.00% | pass |
| baseplate | 1 | 90.2 × 37.3 × 6.9 | 2.40 mm | 0.00% | pass |

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin, cladding and bumpers) is modelled in 3DJ CAD: [`src/comet-shell.3dj.js`](src/comet-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/comet-shell.step`](exports/comet-shell.step). [`src/comet.py`](src/comet.py) adds the wheel arches, axle channels and details; every fit value comes from `shared/garage.py`.
- Below a sill line 3.8 mm above the underside the body leans in: 2.6 mm along the rockers and 3 mm under the nose and tail. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- A band of lower cladding 5.6 mm tall and 1.4 mm proud runs right round the car as rocker panels, a chin and a rear valance, and the arch flares grow out of it. The bumper bars float 4 mm above the underside on a shadow line over the chin, with their undersides leaning out at about 52° from the bed. These surfaces were picked from SketchMonkey concept sketches of the car.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
