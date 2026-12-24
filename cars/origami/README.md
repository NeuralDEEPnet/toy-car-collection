# Origami

Neo-retro wedge coupe in flat planes: a long falling bonnet, a crisp shoulder crease, lime light bars across the nose and tail, a splitter lip and a fastback glasshouse. Built from three views in flat planes: a wedge side with a long falling bonnet, a plan cut back at the corners and a cross-section with a crisp shoulder crease, plus a separate chamfered glasshouse, lime light bars and a splitter lip, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 72.0 × 35.9 × 19.7 mm, the size of a common die-cast car |
| Wheels | 13 mm and 16 mm deep-dish by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid. Add a brim on a bed-slinger.
- Windows, lights and stripes are 0.5 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 46 min and 13.4 g, both wheelsets together about 37 min and 6.6 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/origami-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 72.0 × 34.8 × 15.8 | 0.70 mm | 5.87% | review |
| wheelset-16mm | 1 | 16.0 × 16.0 × 35.9 | 3.42 mm | 0.25% | pass |
| wheelset-13mm | 1 | 13.0 × 13.0 × 35.9 | 2.83 mm | 0.22% | pass |

Design pass: the glasshouse sits on the crease line, the bonnet line over the front axle is as low as the snap-in bearing under it allows at this size, and the rear glass is a 0.5 mm recess on the fastback slope, so no layer starts in mid-air.

Why **review**: two gates need a look on a real print before this car moves to `print-checked`. Overhang: 5.87% of the surface counts as overhang, against a limit of 5%. Three quarters of it is short flat bridges, each under 8 mm long and anchored at both ends: the caps over the two clip pockets with the bearing roofs (3.6%), and the flat tops of the `basket` wheel-arch roofs (0.9%). This is the lowest car in the collection, so nearly all of each clip pocket is capped flat. No layer starts in mid-air. Wall: 1.13% of the surface measures under 0.8 mm, against a limit of 0.5%, at the edges of the glasshouse recesses and the nose light bar.

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 25 to 36 N in PLA and 14 to 20 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/origami.py`](src/origami.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
