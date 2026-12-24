# Wangan GT

Neo-retro grand tourer in flat planes: a long low bonnet, a shoulder crease, a low fastback, a charcoal lower band with squared flares, and warm light bars nose and tail. Sketched first in SketchMonkey, then built from three chamfered views and simple blocks, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 73.2 × 34.5 × 20.7 mm, the size of a common die-cast car |
| Wheels | 13 mm and 14 mm five-spoke by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid. Add a brim on a bed-slinger.
- Windows, lights and stripes are 0.5 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 50 min and 14.1 g, both wheelsets together about 34 min and 5.9 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/wangan-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 73.2 × 33.7 × 16.8 | 1.28 mm | 5.72% | review |
| wheelset-14mm | 1 | 14.0 × 14.0 × 34.5 | 1.68 mm | 0.00% | pass |
| wheelset-13mm | 1 | 13.0 × 13.0 × 34.5 | 1.56 mm | 0.00% | pass |

Design pass: smaller 13 mm front wheels let the bonnet sit low over the front arch, as low as the snap-in bearing under it allows, the charcoal parts (lip, sills, diffuser, flares) show in the roof colour in the app, and the three bonnet vents are 0.4 mm recesses.

Why **review**: one gate needs a look on a real print before this car moves to `print-checked`. Overhang: 5.72% of the surface counts as overhang, against a limit of 5%. Most of it is short flat bridges, each under 8 mm long and anchored at both ends: the caps over the two clip pockets with the bearing roofs (3.2%), and the flat tops of the `basket` wheel-arch roofs (1.5%). At the first size the car passed this gate at 4.9%; the smaller car has the same bearings under a lower bonnet. No layer starts in mid-air, and the wall gate passes.

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 28 to 32 N in PLA and 15 to 17 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/wangan.py`](src/wangan.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
