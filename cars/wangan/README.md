# Wangan GT

Nineties grand tourer: a smooth rounded body with a long bonnet, an arched cabin and swelling rear haunches, four round lamps in two teardrop units on the nose, two round tail lamps in an ellipse on each side, a rounded mouth with corner inlets, a front splitter, a rear diffuser, one big tail pipe and a tall hoop wing.

![Wangan GT](renders/wangan-hero.png)

| | |
| --- | --- |
| Style | retro nineties grand tourer |
| Size | 73.4 × 32.0 × 22.8 mm, the size of a common die-cast car |
| Wheels | 13 mm and 14 mm five-spoke by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 04 min and 14.4 g, both wheelsets together about 0 h 35 min and 5.2 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/wangan-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-27, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 73.4 × 30.9 × 18.9 | 1.16 mm | 4.50% | pass |
| wheelset-13mm | 1 | 13.0 × 13.0 × 32.0 | 1.56 mm | 1.54% | pass |
| wheelset-14mm | 1 | 14.0 × 14.0 × 32.0 | 1.68 mm | 1.42% | pass |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 30 N in PLA and 16 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`base`, `cabin`, `diffuser`, `handles`, `mirrors`, `skirts`, `splitter`, `tips`, `wing`) are modelled in 3DJ CAD: [`src/wangan-shell.3dj.js`](src/wangan-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/wangan-shell.step`](exports/wangan-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/wangan.py`](src/wangan.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- What makes it read: one smooth rounded body, four round lamps in two swept teardrop units on the nose, an ellipse with two round lamps on each side of the tail, wide rear haunches and a tall hoop wing.
- The body is drawn as smooth curves through a few keys and lofted through 33 cross-sections (`stations` in the shell kit), so its facets are narrow. The hoop wing is one solid block standing on the tail with its opening engraved from both sides, so nothing bridges and nothing thin sticks out.
- Details: mirrors, handles, raised round lamps, a rounded mouth with two corner inlets, a front splitter, side skirts, a rear diffuser and one big tail pipe.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- A low-poly tribute to the shape of a classic nineties twin-turbo grand tourer. It carries no brand name, logo or badge. See the design rules in [`docs/design-rules.md`](../../docs/design-rules.md).
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
