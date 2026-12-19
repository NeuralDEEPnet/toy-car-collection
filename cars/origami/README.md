# Origami

Neo-retro wedge coupe in flat planes: a long falling bonnet, a crisp shoulder crease, lime light bars across the nose and tail, a splitter lip and a fastback glasshouse. Built from three views in flat planes: a wedge side with a long falling bonnet, a plan cut back at the corners and a cross-section with a crisp shoulder crease, plus a separate chamfered glasshouse, lime light bars and a splitter lip, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 100.0 × 50.0 × 27.4 mm |
| Wheels | 18 mm and 22 mm deep-dish by default, captive one-piece wheelsets from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid. Add a brim on a bed-slinger.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/origami-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 100.0 × 48.4 × 22.0 | 0.91 mm | 5.01% | review |
| wheelset-r11 | 1 | 22.0 × 22.0 × 50.0 | 4.73 mm | 0.21% | pass |
| wheelset-r9 | 1 | 18.0 × 18.0 × 50.0 | 3.86 mm | 0.20% | pass |
| baseplate | 1 | 95.0 × 38.8 × 6.9 | 2.40 mm | 0.00% | pass |

Design pass: the glasshouse sits on the crease line, the bonnet stays 1.2 mm above the front wheel cavity, and the rear glass is a 0.7 mm band on the fastback slope, so no layer starts in mid-air.

Why **review**: the low bonnet uses the `basket` arch roof, whose 9 mm flat top over each wheel is a short bridge anchored at both ends, so the overhang gate counts it (5.0% of the surface, most of it inside the wheel arches). Under 1% of the surface measures under 0.8 mm. Both need a look on a real print before this car moves to `print-checked`.

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/origami.py`](src/origami.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
