# Print settings

The baseline for the whole collection. A car only lists settings in its `car.json` where it differs from this page.

This baseline is a starting point for filament printers. It has not yet been proven on the cars in this repo. Update it when test prints show something better.

## Baseline

| Setting | Bodies | Wheelsets | Why |
| --- | --- | --- | --- |
| Process | Filament (FDM) | Filament (FDM) | The cars are designed around it |
| Nozzle | 0.4 mm | 0.4 mm | Clearances and wall rules assume it |
| Layer height | 0.2 mm | 0.2 mm | Good balance of speed and facet quality. Use 0.16 mm for a cleaner finish |
| Walls | 3 | 4 | A tough skin on the body. On a wheelset, 4 walls leave the 9 mm axle nearly solid |
| Top and bottom layers | 5 | 5 | Closes flat low-poly facets cleanly |
| Infill | 15 % lightning | 40 % gyroid | Lightning infill only grows where a roof needs holding up, so the body is hollow inside |
| Supports | Off | Off | Every part is designed to print without them |
| Bed adhesion | Skirt only | Skirt, or a brim on a bed-slinger | A wheelset is tall and stands on one wheel |
| Orientation | As exported | As exported | Bodies sit on their underside. Wheelsets stand on one wheel |

The two columns are in [`../shared/print-profiles/`](../shared/print-profiles/) as `body.ini` and `wheelset.ini`. They hold only these settings. Load one after your own printer and filament profile:

```
prusa-slicer --export-gcode --load my-printer.ini --load shared/print-profiles/body.ini cars/comet/exports/comet-body.stl
```

In the PrusaSlicer window, set the same five values by hand under Print Settings. Other slicers have the same options under the same names.

## Hollow bodies come from the slicer

The bodies are solid in CAD on purpose. A shell modelled in CAD needs an inner wall, and the slicer gives that wall its own perimeters and solid layers, which costs as much as the infill it replaces. Lightning infill leaves the inside empty except for thin branches under the roof.

Measured on the Comet body with PrusaSlicer 2.7.2 (Prusa MINI with input shaper, 0.20 mm SPEED profile, Prusament PLA, 3 walls, 5 top and bottom layers):

| Body | Infill | Print time | Filament |
| --- | --- | --- | --- |
| Solid model, four-part design | 15 % gyroid | 2 h 04 | 40.0 g |
| Shell modelled in CAD, 1.8 mm walls, vaulted ceiling | 15 % gyroid | 2 h 17 | 40.8 g |
| Solid model with the snap bearings | 15 % gyroid | 2 h 18 | 43.3 g |
| **Solid model with the snap bearings** | **15 % lightning** | **1 h 56** | **33.6 g** |

A lightning body is a skin about 1.3 mm thick with very little behind it. If a car has to take rougher play, slice the body with 15 % gyroid instead: it costs about 10 g and 20 minutes more.

## Print time and filament, before and after

Every car sliced as the print jobs it needs, with the settings above. "Before" is the four-part design (body and baseplate in one job with 15 % gyroid, both wheelsets in another, plus a screw). "After" is the three-part design (the body with lightning infill, both wheelsets in another job).

| Car | Before: time | Before: filament | After: time | After: filament | Time | Filament |
| --- | --- | --- | --- | --- | --- | --- |
| Comet | 3 h 22 | 59.4 g | 3 h 00 | 48.1 g | -11% | -19% |
| Pebble | 3 h 47 | 71.3 g | 2 h 58 | 51.5 g | -21% | -28% |
| Mesa | 3 h 19 | 59.8 g | 2 h 56 | 48.5 g | -11% | -19% |
| Dart | 3 h 12 | 57.0 g | 2 h 53 | 47.0 g | -9% | -18% |
| Vektor | 3 h 27 | 60.5 g | 3 h 08 | 49.4 g | -9% | -18% |
| Hexa | 4 h 09 | 74.1 g | 3 h 37 | 59.9 g | -13% | -19% |
| Pod | 3 h 43 | 69.4 g | 2 h 59 | 51.2 g | -20% | -26% |
| Boxer 73 | 3 h 10 | 55.0 g | 2 h 47 | 45.2 g | -12% | -18% |
| Origami | 2 h 52 | 49.4 g | 2 h 37 | 41.7 g | -9% | -16% |
| Wangan GT | 2 h 52 | 50.0 g | 2 h 38 | 41.9 g | -8% | -16% |
| Touge | 3 h 27 | 63.2 g | 2 h 53 | 48.8 g | -16% | -23% |
| **All eleven** | 37 h 25 | 669 g | 32 h 32 | 533 g | -13% | -20% |

These are slicer estimates from `scripts/slice_times.py`, not timed prints, and they depend on the printer profile. Run the script with your own profile to get your own figures; it writes them into each `car.json` under `print_settings.sliced`.

## Wheelsets that do not break

A wheelset prints standing, so its layers run across the axle, and a printed part is weakest between layers. Three things make the axle hold.

- **A 9 mm axle.** It has 3.4 times the bending strength of the old 6 mm one, and the wheel's cone runs into it through a fillet instead of a corner.
- **4 walls.** They fill almost all of the axle with continuous rings.
- **Good layer bonding.** Print wheelsets at the warm end of the filament's range and do not over-cool them. PETG bonds between layers better than PLA and bends before it breaks.

## Material

| Material | Good for | Watch for |
| --- | --- | --- |
| PLA | Crisp facets and bright colours. The easy default for bodies. Its stiffness makes the snap hold hardest | Brittle: a clip or an axle cracks instead of bending. Softens in a hot car |
| PETG | Tougher and slightly flexible, better for rough play and the safer choice for wheelsets. The clip works at about a third of PETG's yield strain, against more than half of PLA's | Strings more, and the snap holds about half as hard as in PLA |

Avoid brittle or abrasive filled filaments for anything a child will handle.

## Getting the wheels to spin and the snap to work

Most stuck wheels come from the printer, not the design. Check these first.

- **First layer squish.** Too much squish narrows the clip's throat and the slots beside it, which all stand on the bed. Turn on elephant foot compensation and level the first layer carefully.
- **Flow.** Over-extrusion fills clearances. Calibrate flow for the filament you are using.
- **Temperature.** Print at the cooler end of the filament's range with good part cooling, so the gap stays open.
- **Seams.** Keep the seam away from the axle so it does not leave a bump inside the bearing.
- **Break it in.** Give each wheel a firm twist after the print cools.
- **Free the clip.** Before the first wheelset goes in, check that the slot on each side of every clip is open all the way round. A slot that is bridged over by a stray strand stops the clip opening.

Print the two coupons from [`../shared/test-prints/`](../shared/test-prints/) before a batch: the bearing coupon shows which clearance spins freely on your printer, and the snap coupon shows which clip tightness clicks in and holds. Log the results in [`../shared/README.md`](../shared/README.md).

## Per-car settings

Each car records its settings in `cars/<car-name>/car.json` under `print_settings`, and explains anything unusual in its own README.
