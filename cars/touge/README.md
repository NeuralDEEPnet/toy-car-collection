# Touge

Eighties three-door hatch in panda two-tone: pop-up lamp pods on a flat wedge nose, a long sloping hatch glass, black bumpers and sills, door mirrors, raised lamps, a tail spoiler, a front lip and twin tail pipes.

![Touge](renders/touge-hero.png)

| | |
| --- | --- |
| Style | retro eighties hatch coupe |
| Size | 73.3 × 32.0 × 24.6 mm, the size of a common die-cast car |
| Wheels | 13 mm six-spoke by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 03 min and 15.2 g, both wheelsets together about 0 h 32 min and 4.8 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/touge-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## See-through version

Right-hand-drive hatch with a helmeted robot driver, a steering wheel, two bucket seats and a parcel on the back shelf, seen through open side windows.

Print `exports/touge-body-open.stl` in place of the body, with two wheelsets as usual. It keeps the car's roof; the side windows are cut open in the same shape as the black windows of the standard car, and the cabin is part of the body print, with no supports. Its print check reads `review`: the flat window tops are bridges, the roof edge above the windows is very thin, and the overhang area is just over the limit. Not test-printed.

## Print check

Verdict **pass** on 2026-12-26, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 73.3 × 32.0 × 20.7 | 1.41 mm | 4.38% | pass |
| wheelset | 2 | 13.0 × 13.0 × 31.7 | 2.48 mm | 2.10% | pass |
| see-through body | 1 | 73.3 × 32.0 × 20.7 | 0.79 mm | 4.94% | review |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 33 N in PLA and 18 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`band`, `base`, `bumper-front`, `bumper-rear`, `cabin`, `handles`, `lip`, `mirrors`, `plates`, `pods`, `spoiler`, `tips`) are modelled in 3DJ CAD: [`src/touge-shell.3dj.js`](src/touge-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/touge-shell.step`](exports/touge-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/touge.py`](src/touge.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- What makes it read: a flat wedge nose with two raised lamp pods, an upright cabin with a long sloping hatch glass, a dark lower half under body-colour panels, amber corner lamps and a wide tail lamp band with a dark centre panel. The dark lower half is its own solid (`band`) and shows in the roof colour. Switch off `Pop-up lamps raised` in the 3DJ script for a lamps-down nose.
- The windscreen and the hatch glass are leaning recesses (`lean_z` in `shared/garage.py`), cut square to the sloping surface so their edges keep a full wall.
- Details: door mirrors and handles, raised lamps and indicators, a tail spoiler, a front lip, two tail pipes and a blank number plate at each end.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- A low-poly tribute to the shape of a classic eighties rear-drive hatch coupe. It carries no brand name, logo or badge. See the design rules in [`docs/design-rules.md`](../../docs/design-rules.md).
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
