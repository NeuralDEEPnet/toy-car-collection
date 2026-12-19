# Touge

Neo-retro boxy hatch in flat planes: a shoulder crease nose to tail, dark squared flares, bumpers, sills and roof spoiler, and a cyan tail light bar. Built from three views and chamfered blocks: a flat-bonnet lower body with a full-length shoulder crease, a boxy glasshouse, and dark chunky flares, bumpers, sills and a roof spoiler, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 101.2 × 48.0 × 41.8 mm |
| Wheels | 20 mm cross-mesh by default, captive one-piece wheelsets from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports. The bonnet is tall enough for the squared `suv` arch openings and the standard pointed arch roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid. Add a brim on a bed-slinger.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/touge-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 101.2 × 46.4 × 36.4 | 1.54 mm | 1.61% | pass |
| wheelset | 2 | 20.0 × 20.0 × 48.0 | 4.65 mm | 0.08% | pass |
| baseplate | 1 | 96.2 × 38.0 × 6.9 | 2.40 mm | 0.00% | pass |

Design pass: the lower body is the intersection of three chamfered views (side, plan and a cross-section that leans in above the crease), so every panel is a flat plane with a 1.4 mm chamfer. The dark parts (flares, bumpers, sills, spoiler) show in the roof colour in the app; on a print, paint them or use a multi-material printer.

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/touge.py`](src/touge.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
