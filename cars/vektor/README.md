# Vektor

Cyberpunk endurance racer: a raked wedge on staggered wheels, a canopy cabin with a spine behind it, a V of light across the nose, swept twin fins, shoulder intakes, wheel louvres and a jet exhaust under the tail light blade.

![Vektor](renders/vektor-hero.png)

| | |
| --- | --- |
| Style | cyberpunk endurance racer |
| Size | 72.1 × 32.0 × 28.1 mm, the size of a common die-cast car |
| Wheels | 13 mm and 16 mm hex dish by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 12 min and 16.3 g, both wheelsets together about 0 h 39 min and 5.9 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/vektor-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-26, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 72.1 × 31.5 × 24.2 | 1.60 mm | 3.08% | pass |
| wheelset-13mm | 1 | 13.0 × 13.0 × 32.0 | 1.17 mm | 1.53% | pass |
| wheelset-16mm | 1 | 16.0 × 16.0 × 32.0 | 1.44 mm | 1.20% | pass |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 23 N in PLA and 13 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`base`, `cladding`, `fins`, `handles`, `jet`, `mirrors`, `pods`, `spine`, `splitter`, `top`) are modelled in 3DJ CAD: [`src/vektor-shell.3dj.js`](src/vektor-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/vektor-shell.step`](exports/vektor-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/vektor.py`](src/vektor.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- Styling: a raked wedge on staggered wheels, a canopy cabin, a V of light across the nose, swept twin fins (3.2 mm thick at the root after scaling) and a tail light blade, with chin vents in the dark cladding.
- Details: camera mirrors, handles, a splitter, shoulder pods with open intakes, raised slats over the front wheels, a spine behind the cabin and a jet exhaust.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
