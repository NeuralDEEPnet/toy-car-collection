# Vektor

Raked stance on staggered wheels, canopy cabin, light blades and twin fins. A cyber wedge racer in the collection's low-poly style.

| | |
| --- | --- |
| Style | cyber |
| Size | 100 × 50 × 36.2 mm |
| Wheels | 18 mm / 22 mm hex-dish, captive one-piece wheelsets from [`shared/`](../../shared/) |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/vektor-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-20, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 102.8 × 48.8 × 30.8 | 2.60 mm | 1.75% | pass |
| wheelset-r11 | 1 | 22.0 × 22.0 × 50.0 | 1.98 mm | 0.00% | pass |
| wheelset-r9 | 1 | 18.0 × 18.0 × 50.0 | 1.62 mm | 0.00% | pass |
| baseplate | 1 | 91.6 × 39.4 × 6.9 | 2.40 mm | 0.00% | pass |

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin and cladding) is modelled in 3DJ CAD: [`src/vektor-shell.3dj.js`](src/vektor-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/vektor-shell.step`](exports/vektor-shell.step). [`src/vektor.py`](src/vektor.py) adds the wheel arches, axle channels and details; every fit value comes from `shared/garage.py`.
- Below a sill line 3.4 mm above the underside the body leans in: 2.6 mm along the rockers and 2.8 mm under the nose and tail. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- A band of lower cladding 5.4 mm tall and 1.4 mm proud runs right round the car as rocker panels, a chin and a rear valance, and the arch flares grow out of it. Three vents are notched into the chin, open to the bed. These surfaces were picked from SketchMonkey concept sketches of the car.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
