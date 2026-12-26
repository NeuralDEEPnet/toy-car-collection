# Pod

Cyberpunk city shuttle: a symmetric capsule with a door module that wraps over the roof, four sensor pods on the roof corners, a ring of light on each end and dark bumpers all round.

![Pod](renders/pod-hero.png)

| | |
| --- | --- |
| Style | cyberpunk city shuttle |
| Size | 70.1 × 35.9 × 34.1 mm, the size of a common die-cast car |
| Wheels | 14 mm deep dish by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 11 min and 20.1 g, both wheelsets together about 40 min and 6.2 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/pod-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## See-through version

Driverless shuttle with two benches facing each other across a data crystal, two robot riders and a robot dog, under a clear roof.

Print `exports/pod-body-open.stl` in place of the body, two wheelsets as usual, and `exports/pod-roof-clear.stl` in transparent PETG with [`clear.ini`](../../shared/print-profiles/clear.ini). The side windows are open and the cabin is part of the body print, so it needs no supports. Glue the roof in: it is a small part. Not test-printed, and clear printed plastic looks frosted rather than glassy.

## Print check

Verdict **pass** on 2026-12-26, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 70.1 × 35.7 × 30.2 | 1.60 mm | 2.33% | pass |
| wheelset | 2 | 14.0 × 14.0 × 35.9 | 2.85 mm | 1.44% | pass |
| see-through body | 1 | 70.1 × 35.7 × 28.2 | 1.60 mm | 2.41% | pass |
| clear roof | 1 | 45.0 × 27.2 × 4.0 | 1.40 mm | 4.21% | pass |

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 32 N in PLA and about 18 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`base`, `bumper-front`, `bumper-rear`, `cladding`, `sensors`, `steps`, `top`) are modelled in 3DJ CAD: [`src/pod-shell.3dj.js`](src/pod-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/pod-shell.step`](exports/pod-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/pod.py`](src/pod.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Styling: a symmetric capsule with a door module that wraps over the roof in a second colour, pane windows, and a raised ring of eight light segments on each end: the trim colour at the front, the lamp colour at the rear.
- Details: a sensor pod on each corner of the roof, a door with two windows, light strips along the waist, side steps and a bumper at each end.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
