# Boxer 73

Seventies rear-engined coupe: round lamps standing proud on raised wings, one roof arc from windscreen to tail, wide rear haunches, a ducktail, bumper overriders, door mirrors, a tail pipe and a raised side stripe with wheels to match.

![Boxer 73](renders/boxer-hero.png)

| | |
| --- | --- |
| Style | retro rear-engined coupe |
| Size | 73.8 × 32.0 × 26.4 mm, the size of a common die-cast car |
| Wheels | 13 mm and 14 mm petal by default, one-piece wheelsets that snap into the body, from [`shared/`](../../shared/). Every face in `WHEEL_STYLES` fits |
| Parts | 3 printed pieces: the body and two wheelsets. No screw, no glue. Nothing prints in place |
| Ages | 3 and over: a loose wheelset and the roof add-ons are small parts |
| Status | print-checked |

## Printing

- Body: flat on its underside, no supports, with lightning infill so it is hollow under a 3-wall skin.
- Wheelsets: standing on one wheel, 4 walls and 40% infill, with small areas filled solid, so the 7 mm axle prints solid.
- Windows and dark intakes are recesses about 0.5 mm deep with sloped edges, and lamps and light bars stand proud of the body, so both are easy to paint or to print as a filament swap. Glass, trim and lamps are three separate groups, so each can take its own colour.

Sliced with PrusaSlicer 2.7.2 for a Prusa MINI with input shaper (0.2 mm layers, PLA): the body takes about 1 h 05 min and 14.6 g, both wheelsets together about 0 h 34 min and 5.2 g. These are slicer estimates, not timed prints.

Assembly: turn the body over, lay a wheelset across its bearing and push the axle down with both thumbs until it clicks past the clip. Do the same with the other one. That is the whole car: no baseplate, no screw, no glue.

`exports/boxer-printplate.stl` has every part of this car arranged on one bed. The roof carries a flush socket for the push-on parts in [`shared/addons/`](../../shared/addons/).

## Print check

Verdict **pass** on 2026-12-26, every part. Evidence is in [`print-check/`](print-check/).

| Part | Qty | Size as printed (mm) | Thinnest wall | Overhang area | Verdict |
| --- | --- | --- | --- | --- | --- |
| body | 1 | 73.8 × 30.8 × 22.5 | 1.36 mm | 4.55% | pass |
| wheelset-13mm | 1 | 13.0 × 13.0 × 32.0 | 3.25 mm | 1.64% | pass |
| wheelset-14mm | 1 | 14.0 × 14.0 × 32.0 | 3.49 mm | 1.55% | pass |

**Track.** 32 mm at its widest, to run in standard orange die-cast track. By CAD it clears a loop of 89 mm radius without a roof add-on. Not tried on a track at this size yet. See [track fit](../../docs/track-fit.md).

CAD assembly: 0.35 mm of clearance round the 7 mm axle, 0.32 mm minimum gap anywhere between wheelset and body, 0.0 mm³ interference. Each clip is calculated to hold its axle against a straight pull of about 30 N in PLA and 16 N in PETG. A pull on one wheel levers the axle, so expect a third to a half of that. The clearance and the snap are **untested** until a print is logged in [`shared/README.md`](../../shared/README.md).

## Notes

- The body solids (`base`, `blocks`, `cabin`, `cap`, `ducktail`, `handles`, `lamps`, `lip`, `mirrors`, `tips`) are modelled in 3DJ CAD: [`src/boxer-shell.3dj.js`](src/boxer-shell.3dj.js), with the solids it exports in `src/shell/` and an editable B-Rep copy in [`exports/boxer-shell.step`](exports/boxer-shell.step). The script, the solids and the STEP are at master size, 1.39 times the printed car; the build shrinks them. [`src/boxer.py`](src/boxer.py) adds the wheel arches, snap-in bearings and details; every fit value comes from `shared/garage.py`.
- What makes it read: round lamps on drums that stand proud of raised front wings, with the bonnet dropping between them; one roof arc from the windscreen to the tail; rear haunches wider and higher than the doors; a ducktail; a three-slat engine grille; and a side stripe with the wheels in the same colour.
- The body is a loft through cross-sections (`stations` in the shell kit), so the wings, the waist and the haunches are one continuous surface. The rear arches use the pointed cavity behind a 1 mm skin, so the haunch carries no flat roof over the wheel.
- Details: door mirrors, handles, a raised side stripe, two engine-lid slats, overriders on both bumpers, a black filler cap on the front wing, a front lip and one tail pipe.
- The details are part of the body, not separate pieces. Their edges are broken, and each one stands on the bed or leans out of the body at an angle that prints without supports. Lamps, light bars and slats are raised blocks. There are no thin cut lines for doors or bonnets: at this size they close up or print ragged.
- A low-poly tribute to the shape of a classic seventies rear-engined sports coupe. It carries no brand name, logo or badge. See the design rules in [`docs/design-rules.md`](../../docs/design-rules.md).
- For children of three and over. A wheelset is one piece, so a wheel cannot come off its axle, but at this size a wheelset that is pulled out fits the small-parts cylinder, and so does every roof add-on. An adult snaps the wheelsets in and checks how hard a pull on one wheel it takes to get them out again. A drop of glue in the slot beside each clip fixes them for good: see [`shared/`](../../shared/).
