# Boxer 73

Bauhaus rear-engined coupe: a chamfered slab, one circle for the whole roof and two round lamp pods on the wings. Built from three simple solids, Bauhaus style: a chamfered slab, a roof cut from one circle, and two cylinder lamp pods, designed by Neural Deep Net.

| | |
| --- | --- |
| Style | retro |
| Size | 100.0 × 48.0 × 36.0 mm |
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
| body | 1 | 100.0 × 46.4 × 30.6 | 0.68 mm | 4.57% | review |
| wheelset-r10 | 1 | 20.0 × 20.0 × 48.0 | 5.99 mm | 0.07% | pass |
| wheelset-r11 | 1 | 22.0 × 22.0 × 48.0 | 5.99 mm | 0.02% | pass |
| baseplate | 1 | 95.0 × 36.4 × 6.9 | 2.40 mm | 0.00% | pass |

Design pass: the nose and tail taper in plan view, so the wheels sit at the corners; the frog-eye lamps moved 1.4 mm inboard to stay on the tapered wings.

Why **review**: the body is a smooth loft (rounded sections joined by monotone cubic curves), but about 1.2–2.2% of the surface (area-weighted ray samples) still measures under 0.8 mm, at flare rims and the edges of the window and lamp recesses, against about 0.1% on the earlier cars. The low bonnet uses the `basket` arch roof, whose 9 mm flat top over each wheel is a short bridge anchored at both ends; the layer check counts those bridge layers. Both need a look on a real print before this car moves to `print-checked`.

CAD assembly: 0.35 mm minimum gap between wheelset and body, 0.0 mm³ interference. This clearance is **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- Shape lives in [`src/boxer.py`](src/boxer.py): smooth lofted sections (`loft()` rounds each corner and joins the stations with monotone cubic curves), every fit value from `shared/garage.py`.
- An original design inspired by an era, not a copy of a production car, logo or badge.
- Loose wheelsets and baseplates are small parts. An adult assembles the car and checks the baseplate is fixed.
