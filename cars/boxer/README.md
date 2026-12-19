# Boxer 73

Seventies rear-engined coupe: frog-eye lamps up on the wings, one long roof arc, flared rear arches and a ducktail. A retro rear-engined coupe in the collection's low-poly style, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 100.8 × 48.0 × 36.8 mm |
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
| body | 1 | 100.8 × 46.4 × 31.4 | 0.49 mm | 4.81% | review |
| wheelset-r10 | 1 | 20.0 × 20.0 × 48.0 | 5.99 mm | 0.07% | pass |
| wheelset-r11 | 1 | 22.0 × 22.0 × 48.0 | 5.99 mm | 0.02% | pass |
| baseplate | 1 | 95.8 × 38.0 × 6.9 | 2.19 mm | 0.00% | pass |

Why **review**: the bodies are low-poly lofts with crisp facets, so about 1.2–1.6% of the surface (area-weighted ray samples) measures under 0.8 mm, at facet edges, flare rims and inlay edges, against about 0.1% on the earlier cars. The low bonnet uses the `basket` arch roof, whose 9 mm flat top over each wheel is a short bridge anchored at both ends; the layer check counts those bridge layers. Both need a look on a real print before this car moves to `print-checked`.

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/boxer.py`](src/boxer.py): lofted low-poly sections, every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
