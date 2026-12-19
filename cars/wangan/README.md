# Wangan GT

Neo-retro grand tourer in flat planes: a long low bonnet, a shoulder crease, a low fastback, a charcoal lower band with squared flares, and warm light bars nose and tail. Sketched first in SketchMonkey, then built from three chamfered views and simple blocks, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 101.6 × 48.0 × 28.8 mm |
| Wheels | 18 mm and 20 mm five-spoke by default, captive one-piece wheelsets from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid. Add a brim on a bed-slinger.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/wangan-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 101.6 × 46.8 × 23.4 | 1.57 mm | 4.55% | pass |
| wheelset-r10 | 1 | 20.0 × 20.0 × 48.0 | 2.40 mm | 0.00% | pass |
| wheelset-r9 | 1 | 18.0 × 18.0 × 48.0 | 2.16 mm | 0.00% | pass |
| baseplate | 1 | 96.6 × 38.0 × 6.9 | 2.40 mm | 0.00% | pass |

Design pass: smaller 18 mm front wheels let the bonnet sit low over the front arch, the charcoal parts (lip, sills, diffuser, flares) show in the roof colour in the app, and the three bonnet vents are 0.6 mm recesses.

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/wangan.py`](src/wangan.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
