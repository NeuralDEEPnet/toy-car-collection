# Boxer 73

Neo-retro rear-engined coupe: a three-view body with a shoulder crease, a tumblehome roof cut from one circle, round lamp pods and a cyan tail light bar. Built from three views and simple solids: a lower body with a full-length shoulder crease, a roof cut from one circle with the sides leaning in, two round lamp pods on the wings and a ducktail lip, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 72.9 × 34.5 × 25.9 mm, the size of a common die-cast car |
| Wheels | 14 mm and 16 mm petal by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid. Add a brim on a bed-slinger.
- Windows, lights and stripes are 0.5 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 53 min and 14.6 g, both wheelsets together about 37 min and 6.8 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/boxer-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 72.9 × 33.4 × 22.0 | 1.01 mm | 5.28% | review |
| wheelset-16mm | 1 | 16.0 × 16.0 × 34.5 | 4.68 mm | 0.02% | pass |
| wheelset-14mm | 1 | 14.0 × 14.0 × 34.5 | 4.52 mm | 0.05% | pass |

Design pass: charcoal bumpers and sills (shown in the roof colour in the app) frame the bone body, the round lamps grow out of raised front wings (one hull, so nothing prints over a tunnel), and the rear arch lips reach 0.9 mm further in to stay joined where the flank leans in under the crease. The engine lid has four slats, each slot and rib 1 mm wide, so they print at this size.

Why **review**: two gates need a look on a real print before this car moves to `print-checked`. Overhang: 5.28% of the surface counts as overhang, against a limit of 5%. Two thirds of it is short flat bridges, each under 8 mm long and anchored at both ends: the caps over the two clip pockets with the bearing roofs (2.6%), and the flat tops of the `basket` wheel-arch roofs (1.0%). No layer starts in mid-air. Wall: 0.55% of the surface measures under 0.8 mm, against a limit of 0.5%, at the edges of the lamp lenses and the side windows, where a 0.5 mm recess runs close to a panel edge.

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 21 to 28 N in PLA and 11 to 15 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/boxer.py`](src/boxer.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
