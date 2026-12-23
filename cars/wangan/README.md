# Wangan GT

Neo-retro grand tourer in flat planes: a long low bonnet, a shoulder crease, a low fastback, a charcoal lower band with squared flares, and warm light bars nose and tail. Sketched first in SketchMonkey, then built from three chamfered views and simple blocks, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 101.6 × 48.0 × 28.8 mm |
| Wheels | 18 mm and 20 mm five-spoke by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the 9 mm axle is nearly solid. Add a brim on a bed-slinger.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 37 min and 28.5 g, both wheelsets together about 1 h 00 min and 13.4 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/wangan-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 101.6 × 46.8 × 23.4 | 1.55 mm | 4.94% | pass |
| wheelset-r10 | 1 | 20.0 × 20.0 × 48.0 | 2.40 mm | 0.00% | pass |
| wheelset-r9 | 1 | 18.0 × 18.0 × 48.0 | 2.16 mm | 0.00% | pass |

Design pass: smaller 18 mm front wheels let the bonnet sit low over the front arch, the charcoal parts (lip, sills, diffuser, flares) show in the roof colour in the app, and the three bonnet vents are 0.6 mm recesses.

CAD assembly: 0.35 mm of clearance round the axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 40 to 48 N in PLA and 22 to 26 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/wangan.py`](src/wangan.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- A wheelset is one piece, so a wheel cannot come off its axle, and a wheelset that is pulled out is too long to fit the small-parts cylinder. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again.
