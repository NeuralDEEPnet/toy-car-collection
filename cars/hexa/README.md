# Hexa

Tall angular rover on 19 mm hex-dish wheels with a roof pod and quad lamps. A cyber rover in the collection's low-poly style.

| | |
| --- | --- |
| Style | cyber |
| Size | 70.7 × 37.4 × 34.7 mm, the size of a common die-cast car |
| Wheels | 19 mm hex-dish, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows, lights and stripes are 0.5 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 06 min and 18.2 g, both wheelsets together about 51 min and 10.5 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/hexa-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-24, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 70.7 × 37.0 × 28.7 | 1.58 mm | 2.37% | pass |
| wheelset | 2 | 19.0 × 19.0 × 37.4 | 1.71 mm | 0.00% | pass |

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 19 N in PLA and 10 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin, cladding and bumpers) is modelled in 3DJ CAD: [`src/hexa-shell.3dj.js`](src/hexa-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/hexa-shell.step`](exports/hexa-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/hexa.py`](src/hexa.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Below a sill line 3.3 mm above the underside the body leans in: 2.2 mm along the rockers and 2.4 mm under the nose and tail. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- A band of lower cladding 5.5 mm tall and 1 mm proud runs right round the car as rocker panels, a chin and a rear valance, and the arch flares grow out of it. On Hexa the cladding and the flares are in the bumper colour. The bumper bars float 4.3 mm above the underside on a shadow line over the chin, with their undersides leaning out at about 52° from the bed. Three notches in the chin leave skid-plate ribs, open to the bed. These surfaces were picked from SketchMonkey concept sketches of the car.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
