# Print settings

The baseline for the whole collection. A car only lists settings in its `car.json` where it differs from this page.

This baseline is a starting point for filament printers. It has not yet been proven on the cars in this repo. Update it when test prints show something better.

## Baseline

| Setting | Bodies | Wheelsets | Why |
| --- | --- | --- | --- |
| Process | Filament (FDM) | Filament (FDM) | The cars are designed around it |
| Nozzle | 0.4 mm | 0.4 mm | Clearances and wall rules assume it |
| Layer height | 0.2 mm | 0.2 mm | Good balance of speed and facet quality. Use 0.16 mm for a cleaner finish |
| Walls | 3 | 4 | A tough skin on the body. On a wheelset, the walls are most of the 7 mm axle |
| Top and bottom layers | 5 | 5 | Closes flat low-poly facets cleanly |
| Infill | 15 % lightning | 40 % gyroid, and any infill area under 20 mm² printed solid | Lightning infill only grows where a roof needs holding up, so the body is hollow inside. The solid rule fills the core of the axle and its fillets, and leaves the wheels at 40 % |
| Supports | Off | Off | Every part is designed to print without them |
| Seam position | Any | Aligned | Puts every seam in the groove along the axle, so no bump turns in the bearing |
| Bed adhesion | Skirt only | Skirt, or a brim on a bed-slinger | A wheelset is tall and stands on one wheel |
| Orientation | As exported | As exported | Bodies sit on their underside. Wheelsets stand on one wheel |

The two columns are in [`../shared/print-profiles/`](../shared/print-profiles/) as `body.ini` and `wheelset.ini`. They hold only these settings. Load one after your own printer and filament profile:

```
prusa-slicer --export-gcode --load my-printer.ini --load shared/print-profiles/body.ini cars/comet/exports/comet-body.stl
```

In the PrusaSlicer window, set the same values by hand under Print Settings; the solid rule is "Solid infill threshold area" under Infill. Other slicers have the same options under similar names ("minimum sparse infill threshold" or "minimum infill area"). If yours has no such option, print the wheelsets at 100 % infill instead: it costs 1 to 3 g a car.

## Hollow bodies come from the slicer

The bodies are solid in CAD on purpose. A shell modelled in CAD needs an inner wall, and the slicer gives that wall its own perimeters and solid layers, which costs as much as the infill it replaces. Lightning infill leaves the inside empty except for thin branches under the roof.

Measured on the first Comet body, which was 101 mm long, with PrusaSlicer 2.7.2 (Prusa MINI with input shaper, 0.20 mm SPEED profile, Prusament PLA, 3 walls, 5 top and bottom layers):

| Body | Infill | Print time | Filament |
| --- | --- | --- | --- |
| Solid model, four-part design | 15 % gyroid | 2 h 04 | 40.0 g |
| Shell modelled in CAD, 1.8 mm walls, vaulted ceiling | 15 % gyroid | 2 h 17 | 40.8 g |
| Solid model with the snap bearings | 15 % gyroid | 2 h 18 | 43.3 g |
| **Solid model with the snap bearings** | **15 % lightning** | **1 h 56** | **33.6 g** |

The comparison holds at die-cast size, where the Comet body takes 1 h 06 and 17.7 g with lightning infill.

A lightning body is a skin about 1.3 mm thick with very little behind it. If a car has to take rougher play, slice the body with 15 % gyroid instead: at this size it costs 2 to 4 g and 4 to 10 minutes more.

## Print time and filament: three designs

Every car sliced as the print jobs it needs, with the settings above.

- **Four parts, 100 mm.** The first design: body and baseplate in one job with 15 % gyroid, both wheelsets in another, plus a screw.
- **Three parts, 100 mm.** The snap-in design at the first size: the body with lightning infill, both wheelsets in another job.
- **Three parts, die-cast size.** The same design at 0.72 of that size, which is what the repository builds now.

| Car | Four parts, 100 mm | Three parts, 100 mm | Three parts, die-cast size | Against the first design |
| --- | --- | --- | --- | --- |
| Comet | 3 h 22, 59.4 g | 3 h 00, 48.1 g | 1 h 44, 23.7 g | -49% time, -60% filament |
| Pebble | 3 h 47, 71.3 g | 2 h 58, 51.5 g | 1 h 51, 26.8 g | -51% time, -62% filament |
| Mesa | 3 h 19, 59.8 g | 2 h 56, 48.5 g | 1 h 53, 25.3 g | -43% time, -58% filament |
| Dart | 3 h 12, 57.0 g | 2 h 53, 47.0 g | 1 h 38, 21.7 g | -49% time, -62% filament |
| Vektor | 3 h 27, 60.5 g | 3 h 08, 49.4 g | 1 h 53, 24.8 g | -45% time, -59% filament |
| Hexa | 4 h 09, 74.1 g | 3 h 37, 59.9 g | 2 h 15, 30.0 g | -46% time, -60% filament |
| Pod | 3 h 43, 69.4 g | 2 h 59, 51.2 g | 1 h 51, 26.3 g | -50% time, -62% filament |
| Boxer 73 | 3 h 10, 55.0 g | 2 h 47, 45.2 g | 1 h 39, 21.2 g | -48% time, -61% filament |
| Origami | 2 h 52, 49.4 g | 2 h 37, 41.7 g | 1 h 34, 20.0 g | -45% time, -60% filament |
| Wangan GT | 2 h 52, 50.0 g | 2 h 38, 41.9 g | 1 h 37, 20.7 g | -44% time, -59% filament |
| Touge | 3 h 27, 63.2 g | 2 h 53, 48.8 g | 1 h 37, 21.8 g | -53% time, -66% filament |
| **All eleven** | 37 h 25, 669 g | 32 h 32, 533 g | **19 h 36, 262 g** | **-48% time, -61% filament** |

The die-cast cars, with the body details they carry now, take 40% less print time and 51% less filament than the three-part cars at 100 mm. The time falls less than the volume does, because walls and solid layers, which a small car is mostly made of, take as long per gram as before.

The arrow tread added about 4 minutes of wheelset printing to most cars, and about 7 on Hexa.

These are slicer estimates from `scripts/slice_times.py`, not timed prints, and they depend on the printer profile. Run the script with your own profile to get your own figures; it writes them into each `car.json` under `print_settings.sliced`.

## Wheelsets that do not break

A wheelset prints standing, so its layers run across the axle, and a printed part is weakest between layers. Three things make the axle hold.

- **A 7 mm axle on a small car.** The 6 mm axles that broke were on cars of about 100 mm. With a lever arm 0.72 times as long and a thicker axle, the same push on a wheel loads the joint about 0.45 times as hard, and the wheel's cone runs into the axle through a fillet instead of a corner. A calculation, not a test.
- **4 walls and a solid core.** The slicer fits three rings into a 7 mm axle, and the profile's 20 mm² rule fills the rest solid. Without that rule the core is 40 % infill and only about 70 % of the axle's section is plastic.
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
- **Seams.** Print wheelsets with the seam position set to Aligned (the wheelset profile does this). Each wheelset has a narrow groove along the axle where the seam then lands. A seam set to Random leaves small bumps all round the axle.
- **Plastics.** Unlike plastics tend to slide more freely on each other than a plastic on itself, so PETG wheelsets in a PLA body are worth a try.
- **Break it in.** Give each wheel a firm twist after the print cools.
- **Free the clip.** Before the first wheelset goes in, check that the slot on each side of every clip is open all the way round. A slot that is bridged over by a stray strand stops the clip opening.

Print the two coupons from [`../shared/test-prints/`](../shared/test-prints/) before a batch: the bearing coupon shows which clearance spins freely on your printer, and the snap coupon shows which clip tightness clicks in and holds. Log the results in [`../shared/README.md`](../shared/README.md).

## Per-car settings

Each car records its settings in `cars/<car-name>/car.json` under `print_settings`, and explains anything unusual in its own README.

## Two colours with one nozzle

A body can be printed in two filaments with a single filament change at a layer height. [`../scripts/two_colour.py`](../scripts/two_colour.py) finds the height that agrees best with each car's own two-tone paint, and the showcase offers it as **Two filaments** in the paint shop, with a 3MF that already holds the change for PrusaSlicer (`M600`). On Touge the change sits at 6.8 mm, where the bumpers and the dark lower half end. Print the wheelsets as their own job, or the change would stripe them too.

Checked in PrusaSlicer: the change lands between the 6.8 mm and 7.0 mm layers. No two-colour car is logged as printed yet.
