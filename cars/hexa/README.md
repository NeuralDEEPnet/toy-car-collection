# Hexa

Tall angular rover on 26 mm hex-dish wheels with a roof pod and quad lamps. A cyber rover in the collection's low-poly style.

| | |
| --- | --- |
| Style | cyber |
| Size | 98.2 × 52 × 48.2 mm |
| Wheels | 26 mm hex-dish, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the 9 mm axle is nearly solid.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 2 h 00 min and 36.3 g, both wheelsets together about 1 h 37 min and 23.6 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/hexa-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-23, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 98.2 × 51.4 × 39.8 | 1.60 mm | 2.10% | pass |
| wheelset | 2 | 26.0 × 26.0 × 52.0 | 2.34 mm | 0.00% | pass |

CAD assembly: 0.35 mm of clearance round the axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 31 N in PLA and 17 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin, cladding and bumpers) is modelled in 3DJ CAD: [`src/hexa-shell.3dj.js`](src/hexa-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/hexa-shell.step`](exports/hexa-shell.step). [`src/hexa.py`](src/hexa.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Below a sill line 4.6 mm above the underside the body leans in: 3 mm along the rockers and 3.4 mm under the nose and tail. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- A band of lower cladding 7.6 mm tall and 1.4 mm proud runs right round the car as rocker panels, a chin and a rear valance, and the arch flares grow out of it. On Hexa the cladding and the flares are in the bumper colour. The bumper bars float 6 mm above the underside on a shadow line over the chin, with their undersides leaning out at about 52° from the bed. Three notches in the chin leave skid-plate ribs, open to the bed. These surfaces were picked from SketchMonkey concept sketches of the car.
- A wheelset is one piece, so a wheel cannot come off its axle, and a wheelset that is pulled out is too long to fit the small-parts cylinder. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again.
