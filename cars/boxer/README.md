# Boxer 73

Neo-retro rear-engined coupe: a three-view body with a shoulder crease, a tumblehome roof cut from one circle, round lamp pods and a cyan tail light bar. Built from three views and simple solids: a lower body with a full-length shoulder crease, a roof cut from one circle with the sides leaning in, two round lamp pods on the wings and a ducktail lip, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 99.6 × 48.0 × 36.0 mm |
| Wheels | 20 mm and 22 mm petal by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the 9 mm axle is nearly solid. Add a brim on a bed-slinger.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 39 min and 29.6 g, both wheelsets together about 1 h 07 min and 15.6 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/boxer-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 101.2 × 46.4 × 30.6 | 0.17 mm | 5.09% | review |
| wheelset-r10 | 1 | 20.0 × 20.0 × 48.0 | 5.95 mm | 0.07% | pass |
| wheelset-r11 | 1 | 22.0 × 22.0 × 48.0 | 6.55 mm | 0.02% | pass |

Design pass: charcoal bumpers and sills (shown in the roof colour in the app) frame the bone body, the round lamps grow out of raised front wings (one hull, so nothing prints over a tunnel), and the rear arch lips reach 1.2 mm further in to stay joined where the flank leans in under the crease.

Why **review**: the low bonnet uses the `basket` arch roof, whose 9 mm flat top over each wheel is a short bridge anchored at both ends, so the overhang gate counts it (about 6% of the surface, most of it inside the wheel arches). About 1.5% of the surface measures under 0.8 mm, at the edges of the lamp lenses and window recesses. Both need a look on a real print before this car moves to `print-checked`.

CAD assembly: 0.35 mm of clearance round the axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 33 to 40 N in PLA and 18 to 22 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/boxer.py`](src/boxer.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- A wheelset is one piece, so a wheel cannot come off its axle, and a wheelset that is pulled out is too long to fit the small-parts cylinder. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again.
