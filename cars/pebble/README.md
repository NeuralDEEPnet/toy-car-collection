# Pebble

Cyberpunk microbus: a faceted one-box body with a visor windscreen, a three-pane glass band, a roof scanner pod between roof rails, a sliding-door rail, light strips along the sills, tall overriders with fog lamps and dark armour cladding.

![Pebble](renders/pebble-hero.png)

| | |
| --- | --- |
| Style | cyberpunk microbus |
| Size | 72.1 × 32.0 × 36.9 mm, the size of a common die-cast car |
| Wheels | 14 mm turbofan by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 20 min and 19.7 g, both wheelsets together about 0 h 34 min and 5.4 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/pebble-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## See-through version

Camper van with three rows of seats, a robot at the wheel, a robot dog beside it and strapped crates in the back, seen through open side windows.

Print `exports/pebble-body-open.stl` in place of the body, with two wheelsets as usual. It keeps the car's roof; the side windows are cut open in the same shape as the black windows of the standard car, and the cabin is part of the body print, with no supports. Its print check reads `review`: the flat window tops are bridges, which the check counts as layers starting in the air. Not test-printed.

## Print check

Verdict **pass** on 2026-12-26, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 72.1 × 32.0 × 33.0 | 1.60 mm | 2.06% | pass |
| wheelset | 2 | 14.0 × 14.0 × 32.0 | 2.91 mm | 1.68% | pass |
| see-through body | 1 | 72.1 × 32.0 × 33.0 | 1.40 mm | 2.92% | review |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 30 N in PLA and 16 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`base`, `bumper-front`, `bumper-rear`, `cladding`, `handles`, `mirrors`, `overriders`, `pod`, `rails`, `steps`) are modelled in 3DJ CAD: [`src/pebble-shell.3dj.js`](src/pebble-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/pebble-shell.step`](exports/pebble-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/pebble.py`](src/pebble.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Styling: a faceted one-box body, a visor windscreen, a three-pane glass band, a roof scanner pod that carries the add-on socket, light bars on the face and tall tail lamps, with dark armour cladding and floating bumper bars.
- Details: camera mirrors, handles, roof rails, tall overriders with fog lamps, side steps, a sliding-door rail, a light strip along each sill and engine slats in the tail.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
