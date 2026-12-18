# Print settings

The baseline for the whole collection. A car only lists settings in its `car.json` where it differs from this page.

This baseline is a starting point for filament printers. It has not yet been proven on the cars in this repo. Update it when test prints show something better.

## Baseline

| Setting | Value | Why |
| --- | --- | --- |
| Process | Filament (FDM) | The cars are designed around it |
| Nozzle | 0.4 mm | Clearances and wall rules assume it |
| Layer height | 0.2 mm | Good balance of speed and facet quality. Use 0.16 mm for a cleaner finish |
| Walls | 3 | Gives a tough 1.2 mm skin over the infill |
| Top and bottom layers | 5 | Closes flat low-poly facets cleanly |
| Infill | 15 % gyroid | Light, but stiff enough for play |
| Supports | Off | Every car is designed to print without them |
| Bed adhesion | Skirt only | A brim can fuse print-in-place wheels to the body |
| Orientation | As exported | Files are saved the way they should sit on the bed |

## Material

| Material | Good for | Watch for |
| --- | --- | --- |
| PLA | Crisp facets and bright colours. The easy default | Brittle on thin features, softens in a hot car |
| PETG | Tougher and slightly flexible, better for rough play | Strings more, and print-in-place gaps fuse more easily |

Avoid brittle or abrasive filled filaments for anything a child will handle.

## Getting print-in-place wheels to spin

Most stuck wheels come from the printer, not the design. Check these first.

- **First layer squish.** Too much squish closes the gap at the bottom of the wheel. Turn on elephant foot compensation and level the first layer carefully.
- **Flow.** Over-extrusion fills clearances. Calibrate flow for the filament you are using.
- **Temperature.** Print at the cooler end of the filament's range with good part cooling, so the gap stays open.
- **Seams.** Keep the seam away from the axle so it does not leave a bump inside the bearing.
- **Break it in.** Give each wheel a firm twist after the print cools. A wheel that needs more than that is a failed print-in-place gap, not a wheel to force.

If the wheels still stick, print the clearance coupon from [`../shared/test-prints/`](../shared/test-prints/) and log the result in [`../shared/README.md`](../shared/README.md).

## Per-car settings

Each car records its settings in `cars/<car-name>/car.json` under `print_settings`, and explains anything unusual in its own README.
