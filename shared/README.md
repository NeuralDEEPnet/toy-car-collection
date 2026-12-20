# Shared wheel and axle system

Everything the cars have in common lives here, defined once. A car never carries its own copy of a wheel, an axle, or a clearance value.

## What belongs here

| What | Purpose |
| --- | --- |
| Family constants | Scale, wheel diameters and widths, axle diameter, ground clearance, and the clearance values, as one parametric file every car includes |
| Wheel module | The wheel shapes the collection uses, in retro and cyber flavours, all on the same hub |
| Axle module | The captive one-piece wheelset and its bearing channel, so a wheel cannot be pulled off by hand |
| [`test-prints/`](test-prints/) | `bearing-coupon.stl`: one block with three bearing channels at 0.25, 0.35 and 0.45 mm, marked with one, two or three notches. Print it with any wheelset before a batch |
| [`addons/`](addons/) | Push-on roof parts and the one flush roof socket they share |
| [`shell-kit.3dj.js`](shell-kit.3dj.js) | The 3DJ CAD kit for body shells: three-view bodies, the lower-body undercut, the lower cladding with its chin vents, and bumpers |

## The system: captive one-piece wheelsets

[`garage.py`](garage.py) is the parametric source (Python with `manifold3d`). Every car imports it and only describes its own shape.

A car is built like a die-cast toy: a **body**, a **baseplate**, and two **wheelsets**. A wheelset is one print, a 6 mm axle with a wheel fused on each end. It sits in a channel in the body with a pointed roof, so the axle rides on two contact lines, and the baseplate closes the channel from below. Once the baseplate is pegged, glued and screwed, the wheels cannot be pulled off.

| Constant | Value | Status |
| --- | --- | --- |
| Axle diameter | 6.0 mm | CAD value |
| Axle to channel, radial (`BEARING_GAP`) | 0.35 mm | **untested** |
| Tyre to wheel arch, radial (`ARCH_GAP`) | 1.1 mm | **untested** |
| Wheel to body, axial (`SIDE_GAP`) | 1.2 mm | **untested** |
| Tread width (`TREAD`) | 8.0 mm | CAD value |
| Wheel back cone (`CONE`) | 1.15 mm run per mm of radius, steeper than 45° so wheelsets print standing without supports | CAD value |
| Baseplate thickness (`PLATE_T`) | 2.4 mm | CAD value |
| Baseplate pegs | 4.0 mm peg in a 4.15 mm hole, 4.5 mm long, four per car | **untested** |
| Fixing | one M3 × 8 self-tapping screw, 2.6 mm pilot, plus glue on the pegs | **untested** |
| Wheel radii in use | 9, 10, 11 and 13 mm | CAD value |

Wheel arches: cars with a low bonnet can set `c.arch_roof = 'basket'`: the cavity roof follows the arc to 45°, then 45° shoulders and a short flat bridge at the tyre radius plus `ARCH_GAP` (about 9 mm wide on a 20 mm wheel), and the visible opening follows that same outline. The default `pointed` roof needs about 26.6 mm of body over a 20 mm wheel.

Wheel arches: the visible opening in the body side is a true half circle (`round`) or a squared-off SUV shape (`suv`, used on Hexa and Mesa), framed by a flare 2.6 mm wide and 1.2 mm proud. Behind that 1.6 mm skin the cavity keeps a pointed roof, so the body still prints without supports.

Wheel flavours: `spoke` (retro five-spoke) and `hex` (cyber hex dish) are V-grooves. `mesh`, `turbo`, `dish` and `petal` are pocketed faces whose walls lean about 50°. All six share one profile, axle and fit, print face-down with no support, and fit any car; the showcase's wheel picker swaps between them (`WHEEL_STYLES`).

Engraved details use `pocket()`, which leans every recess wall about 51° so windows, lights and stripes add no overhang and no thin lip.

Body shells from 3DJ CAD: Comet, Pebble, Mesa, Dart, Vektor, Hexa and Pod keep their lower body, cabin, cladding and bumpers in a [3DJ](https://www.3dj.app) script, `cars/<name>/src/<name>-shell.3dj.js`, built with the shared kit in [`shell-kit.3dj.js`](shell-kit.3dj.js). The kit crosses the car's three flat views into one B-Rep solid, then gives it an automotive underside: below one sill line that runs right round the car, the rockers tuck in, the nose and tail valances rake back, and the corners are mitred between the two. Every lean is steeper than 50° from the bed, so the body still prints flat with no supports. `python3 scripts/shell_3dj.py <name>` prints the script to build in 3DJ; the per-part solids it exports are kept in `cars/<name>/src/shell/`, with a STEP copy in `exports/`. `shell()` in `garage.py` loads those solids, and the build cuts the wheel and axle system into them, so a shell holds styling only and no fit values.

Lower cladding comes from the same kit, and so do the bumpers. The moves were picked from SketchMonkey concept sketches of the seven cars, keeping the ones that print flat with no supports.

- **Cladding.** One band right round the car, 1.4 mm proud, that reads as rocker panels along the flanks, a chin under the nose and a valance under the tail. It takes the same undercut as the body, and its top slopes back to the body over 1.6 mm, so there is no ledge. A car passes it to the build as `c.clad`; the arch flares grow out of it. With `c.clad_trim = True` (Hexa) the cladding and the flares take the bumper colour in the showcase, like an off-roader's.
- **Floating bumpers.** A bar 1.7 mm proud that wraps 4.5 mm round each corner, with a 0.8 mm chamfer on its top edge. With a `lift` it sits above the chin instead of on the bed: its underside leans out from the body over 2.6 mm, about 52° from the bed, so a shadow line runs between the bar and the chin and it still prints without supports. A car passes the bars to the build as `c.trim`; the showcase colours them like the hubs, and a flare stops at a bar instead of climbing over or under it.
- **Chin vents.** Notches through the cladding under the nose, open to the bed, each narrowing to 1.8 mm at its roof with sides steeper than 50° (Dart and Vektor as an air dam, Hexa as skid-plate ribs). Leave at least 2.4 mm of chin between two vents.

All of it is part of the body print. Arch flares stay rooted in the body all the way down a tucked rocker, so no slot or knife edge is left on the first layers. Where a bumper's underside crosses the cladding at a body corner, four faces meet in one point; `tm()` in `garage.py` welds the rounding-error vertices a union can leave there, so the exported body stays one closed shell.

Lofted bodies: `loft()`, `station()` and `deck_station()` build a low-poly body from cross-sections along the car (45° rocker tuck, body-side crease, tumblehome, shoulder chamfer, glasshouse). An end with a raised valance automatically gets a 45° chamfer underneath. `drop_slivers()` removes zero-volume boolean debris. These are shape helpers only; they hold no fit values.

Build everything with `python3 scripts/build.py` from the repository root. `scripts/print_check.py` writes the digital print-check evidence for named cars.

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
