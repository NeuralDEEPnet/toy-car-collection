# Detailing small cars

What makes a car of about 75 mm read as detailed, and what the printer can actually show.

## Borrowed from die-cast toys

- **Exaggerate, do not shrink.** A straight scale-down loses the character. Flares, lamps, wheels and wings are drawn bigger than life.
- **Detail both ends.** Lamps in their own colour front and back do more than any line on the side.
- **The wheel is half the car.** A spoke pattern that suits the body's period changes the whole look, and on these cars it is one click in the wheel picker.
- **Glass with something on it.** Wipers and louvres turn a flat black patch into a window.

## What survives a 0.4 mm nozzle

Checked by slicing the parts and rebuilding them from the toolpaths, not yet by a print.

- Raised features 0.85 mm wide or more (1.2 mm on the master drawing) come through at 0.2 mm layers: wipers, louvres, vent slats, grille bars, lamp rounds.
- Vertical bars across an intake print cleanly and shorten the bridge over it. A long horizontal bar across a recess would be a bridge itself.
- Thin cut lines do not survive. Do not add them.
- Every raised block has sloped sides and a 51° underside, so none of it needs supports.

## Print settings

| Profile | Layers | What it is for | Slicer time, three bodies |
| --- | --- | --- | --- |
| [`body.ini`](../shared/print-profiles/body.ini) | 0.2 mm | Everyday prints. All the details above show | 60 to 79 min each |
| plus [`body-detail.ini`](../shared/print-profiles/body-detail.ini) | 0.12 mm | Display pieces: smaller steps on screens, bonnets and roofs | 97 to 131 min each |

The times are PrusaSlicer 2.7.2 estimates for a Prusa MINI with input shaper in PLA, for Touge, Kaido and Apex.
