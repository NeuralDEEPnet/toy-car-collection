# Mesa

Cyberpunk pickup: a faceted cab, a power dome with a lit intake, a bull bar with an orange tow hook, camera mirrors, and an open load bed with sail panels, bed rails, a toolbox and a spare wheel.

![Mesa](renders/mesa-hero.png)

| | |
| --- | --- |
| Style | cyberpunk pickup |
| Size | 74.5 × 32.0 × 29.5 mm, the size of a common die-cast car |
| Wheels | 14 mm hex dish by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 18 min and 18.1 g, both wheelsets together about 0 h 37 min and 5.5 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/mesa-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-26, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 74.5 × 32.0 × 25.6 | 1.35 mm | 2.52% | pass |
| wheelset | 2 | 14.0 × 14.0 × 32.0 | 1.26 mm | 1.41% | pass |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 30 N in PLA and 16 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`base`, `bull`, `bumper-front`, `bumper-rear`, `cladding`, `dome`, `handles`, `hook`, `mirrors`, `rails`, `sails`, `spare`, `steps`, `toolbox`, `top`) are modelled in 3DJ CAD: [`src/mesa-shell.3dj.js`](src/mesa-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/mesa-shell.step`](exports/mesa-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/mesa.py`](src/mesa.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Styling: a faceted cab with a visor windscreen, an open load bed that still carries small cargo, sail panels leaning from the cab onto the bed sides, a light bar across the nose, and dark armour cladding with floating bumper bars.
- Details: camera mirrors, handles, a power dome with a lit intake, a bull bar with lamps, an orange tow hook, a toolbox and a spare wheel in the bed, bed rails, side steps and light strips along the sills, the bed and the tailgate.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
