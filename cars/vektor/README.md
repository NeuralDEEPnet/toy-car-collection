# Vektor

Raked stance on staggered wheels, canopy cabin, light blades and twin fins. A cyber wedge racer in the collection's low-poly style.

| | |
| --- | --- |
| Style | cyber |
| Size | 74.0 × 35.9 × 26.1 mm, the size of a common die-cast car |
| Wheels | 13 mm and 16 mm hex-dish, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/) |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows, lights and stripes are 0.5 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 01 min and 17.2 g, both wheelsets together about 39 min and 6.8 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/vektor-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-24, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 74.0 × 35.1 × 22.2 | 1.58 mm | 3.50% | pass |
| wheelset-16mm | 1 | 16.0 × 16.0 × 35.9 | 1.44 mm | 0.00% | pass |
| wheelset-13mm | 1 | 13.0 × 13.0 × 35.9 | 1.17 mm | 0.00% | pass |

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 25 to 36 N in PLA and 14 to 20 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body shell (lower body, cabin and cladding) is modelled in 3DJ CAD: [`src/vektor-shell.3dj.js`](src/vektor-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/vektor-shell.step`](exports/vektor-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/vektor.py`](src/vektor.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Below a sill line 2.4 mm above the underside the body leans in: 1.9 mm along the rockers and 2 mm under the nose and tail. Every one of those faces is steeper than 50° from the bed, so the body still prints without supports.
- A band of lower cladding 3.9 mm tall and 1 mm proud runs right round the car as rocker panels, a chin and a rear valance, and the arch flares grow out of it. Three vents are notched into the chin, open to the bed. These surfaces were picked from SketchMonkey concept sketches of the car.
- The twin fins are wedges 3.2 mm thick at the root and 2 mm at the top, so they stay sturdy at this size.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
