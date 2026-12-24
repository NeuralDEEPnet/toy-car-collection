# Touge

Neo-retro boxy hatch in flat planes: a shoulder crease nose to tail, dark squared flares, bumpers, sills and roof spoiler, and a cyan tail light bar. Built from three views and chamfered blocks: a flat-bonnet lower body with a full-length shoulder crease, a boxy glasshouse, and dark chunky flares, bumpers, sills and a roof spoiler, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 72.9 × 34.5 × 30.1 mm, the size of a common die-cast car |
| Wheels | 14 mm cross-mesh by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin. The bonnet is tall enough for the squared `suv` arch openings and the standard pointed arch roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid. Add a brim on a bed-slinger.
- Windows, lights and stripes are 0.5 mm recesses with sloped edges, ready for paint or a filament swap.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 03 min and 17.9 g, both wheelsets together about 34 min and 6.1 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/touge-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 72.9 × 33.4 × 26.2 | 1.23 mm | 3.34% | pass |
| wheelset | 2 | 14.0 × 14.0 × 34.5 | 6.99 mm | 0.09% | pass |

Design pass: the lower body is the intersection of three chamfered views (side, plan and a cross-section that leans in above the crease), so every panel is a flat plane with a 1 mm chamfer. The dark parts (flares, bumpers, sills, spoiler) show in the roof colour in the app; on a print, paint them or use a multi-material printer.

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 28 N in PLA and 15 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/touge.py`](src/touge.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
