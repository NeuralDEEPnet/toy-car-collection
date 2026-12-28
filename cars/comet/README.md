# Comet

Cyberpunk muscle fastback: a chisel nose with a cyan light bar, a deep splitter, a bonnet scoop, camera mirrors, light strips along the sills, side pipes, stepped louvres down the rear glass, a magenta tail light bar and twin lit thrusters.

![Comet](renders/comet-hero.png)

| | |
| --- | --- |
| Style | cyberpunk muscle fastback |
| Size | 71.2 × 32.0 × 27.1 mm, the size of a common die-cast car |
| Wheels | 14 mm turbofan by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 08 min and 16.1 g, both wheelsets together about 0 h 34 min and 5.3 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/comet-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-26, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 71.2 × 32.0 × 23.2 | 1.60 mm | 2.76% | pass |
| wheelset | 2 | 14.0 × 14.0 × 31.2 | 2.90 mm | 1.70% | pass |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 28 N in PLA and 15 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`base`, `cladding`, `handles`, `lip`, `louvres`, `mirrors`, `pipes`, `scoop`, `splitter`, `thrusters`, `top`) are modelled in 3DJ CAD: [`src/comet-shell.3dj.js`](src/comet-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/comet-shell.step`](exports/comet-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/comet.py`](src/comet.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Styling: a chisel nose with a full-width light bar, slit side glass, a bonnet scoop, five stepped louvres down the rear glass (each a flat-topped step, so nothing overhangs), a kicked-up tail and a tail light bar. The lower cladding is dark armour with squared arch flares growing out of it.
- Details: camera-pod mirrors with a light in each, handles, a light strip along each sill, a side intake, a deep splitter, side pipes and twin thrusters with lit cores.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
