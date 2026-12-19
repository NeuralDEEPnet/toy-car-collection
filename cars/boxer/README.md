# Boxer 73

Neo-retro rear-engined coupe: a three-view body with a shoulder crease, a tumblehome roof cut from one circle, round lamp pods and a cyan tail light bar. Built from three views and simple solids: a lower body with a full-length shoulder crease, a roof cut from one circle with the sides leaning in, two round lamp pods on the wings and a ducktail lip, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 99.6 × 48.0 × 36.0 mm |
| Wheels | 20 mm and 22 mm petal by default, captive one-piece wheelsets from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 4 printed pieces (body, baseplate, two wheelsets), plus one M3 × 8 screw. Nothing prints in place |
| Status | modelled |

## Printing

- Body: flat on its underside, no supports. Low bonnet over the wheels, so the arches use the `basket` roof from `shared/`.
- Wheelsets: standing on one wheel, 4 walls and 40% infill so the axle is nearly solid. Add a brim on a bed-slinger.
- Baseplate: flat side down, pegs up.
- Windows, lights and stripes are 0.7 mm recesses with sloped edges, ready for paint or a filament swap.

Assembly: drop both wheelsets into the body's channels, glue the four pegs, press the baseplate on, and drive the screw through the centre hole.

`exports/boxer-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 101.2 × 46.4 × 30.6 | 0.16 mm | 5.16% | review |
| wheelset-r10 | 1 | 20.0 × 20.0 × 48.0 | 5.99 mm | 0.07% | pass |
| wheelset-r11 | 1 | 22.0 × 22.0 × 48.0 | 5.99 mm | 0.02% | pass |
| baseplate | 1 | 96.2 × 38.0 × 6.9 | 2.40 mm | 0.00% | pass |

Design pass: charcoal bumpers and sills (shown in the roof colour in the app) frame the bone body, the round lamps grow out of raised front wings (one hull, so nothing prints over a tunnel), and the rear arch lips reach 1.2 mm further in to stay joined where the flank leans in under the crease.

Why **review**: the low bonnet uses the `basket` arch roof, whose 9 mm flat top over each wheel is a short bridge anchored at both ends, so the overhang gate counts it (about 6% of the surface, most of it inside the wheel arches). About 1.5% of the surface measures under 0.8 mm, at the edges of the lamp lenses and window recesses. Both need a look on a real print before this car moves to `print-checked`.

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/boxer.py`](src/boxer.py): chamfered three-view solids from the kit in `shared/garage.py` (`body3`, `cprism`, `ccyl`), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
