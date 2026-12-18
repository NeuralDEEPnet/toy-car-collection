# Shared wheel and axle system

Everything the cars have in common lives here, defined once. A car never carries its own copy of a wheel, an axle, or a clearance value.

## What belongs here

| What | Purpose |
| --- | --- |
| Family constants | Scale, wheel diameters and widths, axle diameter, ground clearance, and the clearance values, as one parametric file every car includes |
| Wheel module | The wheel shapes the collection uses, in retro and cyber flavours, all on the same hub |
| Axle module | The print-in-place axle and the snap-in axle, both captive so a wheel cannot be pulled off by hand |
| [`test-prints/`](test-prints/) | Small coupons that prove a clearance on a real printer before any car depends on it |

Nothing has been added yet. The first wheel and axle design lands here together with the first cars.

## Rules

- **One source of truth.** If a value appears in a car's source, it is included from here, not typed again.
- **Change it here, re-check everywhere.** A change to a shared value means every car that uses it goes back through the print check.
- **Tested means printed.** A clearance is only called tested after a coupon was printed and the wheel spun freely. Log it in the table below. Until then it is a starting value and is labelled that way.
- **Captive wheels.** Whatever the axle type, the wheel must stay on under a firm pull. See [`../docs/design-rules.md`](../docs/design-rules.md).

## Clearance log

Each row is one physical test print. A value with no row here is untested.

| Date | Printer | Material | Nozzle (mm) | Layer (mm) | Axle type | Clearance (mm) | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

Result is one of `spins freely`, `spins after breaking in`, `fused`, or `too loose`.
