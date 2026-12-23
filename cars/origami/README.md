# Origami

Neo-retro wedge coupe in flat planes: a long falling bonnet, a crisp shoulder crease, lime light bars across the nose and tail, a splitter lip and a fastback glasshouse. Built from three views in flat planes: a wedge side with a long falling bonnet, a plan cut back at the corners and a cross-section with a crisp shoulder crease, plus a separate chamfered glasshouse, lime light bars and a splitter lip, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 100.0 × 50.0 × 27.4 mm |
| Wheels | 18 mm and 22 mm deep-dish by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the 9 mm axle is nearly solid. Add a brim on a bed-slinger.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 31 min and 27.1 g, both wheelsets together about 1 h 05 min and 14.6 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/origami-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 100.0 × 48.4 × 22.0 | 0.98 mm | 6.14% | review |
| wheelset-r11 | 1 | 22.0 × 22.0 × 50.0 | 4.70 mm | 0.20% | pass |
| wheelset-r9 | 1 | 18.0 × 18.0 × 50.0 | 4.04 mm | 0.19% | pass |

Design pass: the glasshouse sits on the crease line, the bonnet stays 1.2 mm above the front wheel cavity, and the rear glass is a 0.7 mm band on the fastback slope, so no layer starts in mid-air.

Why **review**: the low bonnet uses the `basket` arch roof, whose 9 mm flat top over each wheel is a short bridge anchored at both ends, so the overhang gate counts it (5.0% of the surface, most of it inside the wheel arches). Under 1% of the surface measures under 0.8 mm. Both need a look on a real print before this car moves to `print-checked`.

CAD assembly: 0.35 mm of clearance round the axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 39 to 54 N in PLA and 22 to 30 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/origami.py`](src/origami.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- A wheelset is one piece, so a wheel cannot come off its axle, and a wheelset that is pulled out is too long to fit the small-parts cylinder. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again.
