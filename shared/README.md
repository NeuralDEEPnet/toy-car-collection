# Shared wheel and axle system

Everything the cars have in common lives here, defined once. A car never carries its own copy of a wheel, an axle, or a clearance value.

## What belongs here

| What | Purpose |
| --- | --- |
| Family constants | Scale, wheel diameters and widths, axle diameter, ground clearance, and the clearance values, as one parametric file every car includes |
| Wheel module | The wheel shapes the collection uses, in retro and cyber flavours, all on the same hub |
| Axle module | The one-piece wheelset and the snap-in bearing in the body that holds it, so no wheel can come off its axle |
| [`test-prints/`](test-prints/) | `bearing-coupon.stl`: one block with three open bearings at 0.25, 0.35 and 0.45 mm. `snap-coupon.stl`: one block with three complete snap-in bearings whose clips are 0.3, 0.4 and 0.5 mm tight, under a roof as low as the lowest bonnet in the collection. One, two or three notches mark the stations. Print both with any wheelset before a batch: about half an hour and 8 g for the two. The snap coupon reads `review` on the overhang gate on purpose: its pocket roofs are the same flat caps as on the lowest cars, so it tests those bridges too |
| [`print-profiles/`](print-profiles/) | The slicer settings for bodies and for wheelsets, as small PrusaSlicer override files |
| [`addons/`](addons/) | Push-on roof parts and the one flush roof socket they share |
| [`shell-kit.3dj.js`](shell-kit.3dj.js) | The 3DJ CAD kit for body shells: three-view bodies, the lower-body undercut, the lower cladding with its chin vents, and bumpers |

**Open cabins.** [`cabin.py`](cabin.py) builds the see-through versions: it cuts each black side window through the wall in the same outline and stands an interior on the floor. Columns flare into the ceiling at 47° or steeper to keep its flat spans short, a low box covers each spring clip, and a column carries the add-on socket where it reaches into the cabin. The flat window tops are bridges.

## The system: three prints, no fasteners

[`garage.py`](garage.py) is the parametric source (Python with `manifold3d`). Every car imports it and only describes its own shape.

A car is three prints: one **body** and two **wheelsets**. There is no baseplate, no screw and no glue.

**The scale.** The cars are the size of common die-cast cars: 70 to 77 mm long and 32 mm wide, on wheels of 13 to 17 mm, so they run in standard track (see [track fit](../docs/track-fit.md)). Every car file, 3DJ shell and add-on is drawn at a master size of about 100 mm, and `SCALE` in `garage.py` (0.72) takes it to the printed size. Only the styling shrinks. The axle, the bearing, the clip, the clearances, the wall over a clip and the roof socket are cut in at their own real millimetres, so a different `SCALE` changes how big the cars look and nothing about how they fit. `wheel_radius()` turns a wheel drawn at master size into a printed wheel of a whole number of millimetres across. A car is still at least 66 mm long, so the car itself does not fit the small parts cylinder. A wheelset and an add-on now do: see the rules below.

**The wheelset** is one print, a 7 mm axle with a wheel fused on each end. Each wheel's back is a cone that blends into the axle over a short fillet, so the joint has no notch. The first cars, at about 100 mm, had 6 mm axles that broke at the wheel. Bending stress there goes with the lever arm over the cube of the diameter: at this size the arm is 0.72 times as long and the axle is 7 mm, so the same push on a wheel loads the joint about 0.45 times as hard as it did on those cars. That is a calculation, not a test. 7 mm is as thick as the axle can be under the lowest bonnets. The saddles also reach 1 mm into the wheel wells, so the axle is held closer to its wheels: by calculation that lowers the stress at the joint by another 10 to 15%.

**What helps it spin.** Friction in a plain bearing comes from the weight on the axle, the pair of plastics and whatever else rubs. The axle cannot get thinner, so the work went into what else rubs. None of this is measured yet.

- **A flat side stop.** Beside each wheel the axle swells into a flat ring, 8.9 mm across, that meets the flat end of the saddle. Pushed sideways, the wheelset slides 0.35 mm and stops on that ring. On the earlier wheelset the sloped fillet ran into the edge of the bore and wedged there.
- **A home for the print seam.** A V groove 0.45 mm deep runs along the axle and the wheel backs. With the seam set to aligned, the slicer starts every outline in that groove, so no seam bump turns in the bearing. Checked in PrusaSlicer on the Comet and Hexa wheelsets, not yet on a print.

**Grip.** Each tyre carries arrow grooves, 1.5 mm wide at the surface and 0.55 mm deep, with walls leaning 40° so they print standing without supports and leave no sharp edge. Expect them to help on carpet, cloth and rough floors. On a smooth table, grip depends on the plastic, not the tread. Both wheels of a wheelset carry the same arrows, so they point the same way; which way that is depends on which way round the wheelset is snapped in.

**The big wheelset.** Monster trucks use `MONSTER` in `garage.py`: 24 mm wheels, 8 mm tyres, deeper arrows (1.0 mm deep, 2.4 mm wide, every 6 mm) and 56 mm over the wheel faces. The axle, bearing, clip, side stop and every clearance are the family values, so it snaps in the same way. It stands the wheels further out than a car's because a bigger wheel needs a longer back cone to print standing up, and the clip needs axle between the two cones: the clips are 11.6 mm long, a little shorter than a car's. A loose big wheelset is too long and too wide for the small parts cylinder. A pull on a bigger wheel levers the axle harder, so expect a monster truck wheelset to come out more easily than the calculated straight pull suggests. **Untested.**

**The giant wheelset.** Emberwing, Ironhorn and Big Block use `GIANT` in `garage.py`: 30 mm wheels, 11.5 mm tyres with deep paddles (1.7 mm deep, 3.6 mm wide, every 8.6 mm) and 70 mm over the wheel faces. The axle, bearing, clip, side stop and every clearance are the family values, and the clips are 11.7 mm long, as on the big wheelset. The trucks stand on the lifted frame in [`monster.py`](monster.py), 11 mm off the floor, with sculpting tools that work in printed millimetres. A wheelset stands 70 mm tall on the bed and is too big for the small parts cylinder. **Untested.**

**Steering.** The five monster trucks set `c.steer = STEER`: their bearings let both axles turn when the truck is pressed on one side. See [steering trucks](../docs/steering.md).

**The bearing** is cut into the underside of the body, so the wheelset goes in from below.

- Beside each wheel sits a fixed **saddle**: an open bore with a short flat roof. The axle rides on that roof along one line, which keeps the friction low. The saddles carry the car, and their outer ends are the side stops.
- Between the saddles sits the **clip**: a spring that is part of the body, with a throat 0.8 mm narrower than the axle. Push the axle in and the clip opens, then closes under it with a click. Slits free the clip from the saddles and a pocket of air frees it from the body, so it hangs only from a rib across its crown.
- The clip's spring is its **flat crown**. It bends along the print layers, the strong direction of a printed part. The legs and shoulders are thick and stay stiff, because bending there would pull layers apart.
- The roof over each clip is a gable at 50°, so the body still prints without supports. Where a low bonnet leaves no room for the gable, the roof is capped with a short bridge on each side of the rib, under at least 1.2 mm of body. On the lowest cars most of the pocket is capped this way, which is why they come closest to the overhang limit: the caps are bridges under 8 mm long, anchored at both ends.

**The body stays solid in CAD.** Only the bearings are cut out. A modelled inner wall costs more filament than it saves, because the slicer gives every surface its own walls and solid layers: a shelled Comet body with a self-supporting vaulted ceiling sliced no lighter and no faster than the solid one. Lightning infill does the hollowing instead. See [`../docs/print-settings.md`](../docs/print-settings.md).

| Constant | Value | Status |
| --- | --- | --- |
| Family scale (`SCALE`) | 0.72 of the master drawing | CAD value |
| Axle diameter (`AXLE_R`) | 7.0 mm | CAD value |
| Axle to bearing, radial (`BEARING_GAP`) | 0.35 mm | **untested** |
| Tyre to wheel arch, radial (`ARCH_GAP`) | 0.8 mm | **untested** |
| Wheel to body, axial (`SIDE_GAP`) | 0.9 mm | **untested** |
| Side play of a seated wheelset (`END_PLAY`) | 0.35 mm each way | **untested** |
| Saddle reach into the wheel well (`END_STOP`) | 1.0 mm | CAD value |
| Side stop ring (`STOP_R`, `STOP_L`, `STOP_H`) | 4.45 mm radius; the axle swells 0.25 mm into it over 0.6 mm | **untested** |
| Seam groove (`SEAM_D`) | V, 0.45 mm deep | **untested** |
| Tread (`TREAD_D`, `TREAD_W`, `TREAD_FLANK`, `TREAD_PITCH`, `TREAD_SWEEP`) | grooves 0.55 mm deep and 1.5 mm wide, walls 40°, one every 3.4 mm, arms 35° from the axle | CAD value |
| Tread width (`TREAD`) | 4.6 mm | CAD value |
| Wheel face outside the body side (`STICK`) | 1.4 mm | CAD value |
| Wheel back cone (`CONE`) | 1.15 mm run per mm of radius, steeper than 45° so wheelsets print standing without supports | CAD value |
| Cone to axle fillet (`FILLET_R`, `FILLET_L`) | 0.6 mm of radius over 1.2 mm of length | CAD value |
| Snap (`SNAP`) | the clip's throat is 0.4 mm narrower than the axle on each side, 6.2 mm across | **untested** |
| Clip crown (`RING_TOP`) | 1.8 mm thick: the spring | **untested** |
| Clip legs (`RING_SIDE`) | 4.0 mm thick | CAD value |
| Clip roof (`CLIP_VAULT`, `CLIP_LIFT`) | 6.4 mm flat bridge, 0.2 mm above the saddles' roofs so the saddles carry the load | **untested** |
| Saddles and slits (`SADDLE_L`, `SLIT`) | 2.2 mm saddle beside each wheel, 0.8 mm slit | CAD value |
| First-layer relief on each slit (`BED_RELIEF`) | a 0.3 mm chamfer, so a squashed first layer cannot bridge it | **untested** |
| Rib (`WEB_W`, `RIB_FILLET`) | 1.6 mm wide with 0.5 mm fillets onto the crown | CAD value |
| Air round the clip (`RELIEF`) | 0.8 mm | **untested** |
| Body over a clip's pocket (`POCKET_ROOF`) | at least 1.2 mm, which is six layers | **untested** |
| Body side that carries an arch opening (`SKIN`) | 1.6 mm | CAD value |
| Roof peg and socket (`POST_L`, `POST_W`, `POST_H`, `SOCKET_GAP`, `SOCKET_RIB`) | peg 8 × 5 × 2.6 mm in a socket 0.2 mm larger per side with 0.3 mm crush ribs | **untested** |
| Printed wheel diameters in use | 13, 14, 16 and 17 mm | CAD value |

### What the clip is calculated to do

`clip_estimate()` in `garage.py` treats half a clip as a curved beam and gives these figures. They are calculations with data-sheet stiffness for printed test bars (PLA about 3.1 GPa, PETG about 1.7 GPa), not measurements. The clips are between 6.3 mm and 11.9 mm long, depending on the car's width and wheel size, and a longer clip holds harder. The shortest are Hexa's, between its big wheels.

| | PLA | PETG |
| --- | --- | --- |
| Straight pull that takes a seated axle out | 19 to 40 N | 10 to 22 N |
| Bending strain in the crown while the axle passes | 1.5% (the data sheet's yield is about 2.9%) | 1.5% (yield about 5.1%) |
| Stress that pulls layers apart, in the shoulders | about 10 MPa | about 6 MPa (layer adhesion on the data sheet: about 18 MPa) |

Two things follow, and both need the snap coupon to settle them.

- A pull on one wheel levers the axle against the far saddle, so it comes out at roughly a third to a half of the straight pull: somewhere between 6 and 18 N in PLA. An adult can take a wheelset out to swap it. A child can too, more easily in PETG than in PLA. The wheelset stays one piece and pushes back in, but at this size it is a **small part**: about 32 mm long, it fits the small parts cylinder (`scripts/build.py` checks every one and records it). That is why the cars are for children of three and over.
- **Glue lock.** If a print should never come apart, put a drop of thick glue into the slot on each side of a clip after the wheelset is in. The clip can then no longer open. Keep the glue out of the bore. Do this for any car a child under three could get hold of, and leave the roof add-ons off it. The glued joint is untested too.

Wheel arches: cars with a low bonnet can set `c.arch_roof = 'basket'`: the cavity roof follows the arc to 43°, then 47° shoulders and a short flat bridge at the tyre radius plus `ARCH_GAP` (about 7 mm wide on a 14 mm wheel), and the visible opening follows that same outline. `arch_roof` also takes one name per axle, such as `('basket', 'pointed')`, for a car with a low bonnet and a tall rear haunch. With `c.arch_skin = True` the opening of a basket arch is drawn as its own outline (`c.arch`) in a face skin 0.7 mm thick (`ARCH_FACE`) instead of following the basket, so a low car can still have squared or fully round openings. The default `pointed` roof reaches 10.3 mm above the axle of a 14 mm wheel, so it needs a bonnet about 19 mm above the ground.

Wheel arches: the visible opening in the body side is a true half circle (`round`) or a squared-off SUV shape (`suv`, used on the cyberpunk cars and on Origami), framed by a flare 1.9 mm wide and 0.9 mm proud. Behind that 1.6 mm skin the cavity keeps a pointed roof, so the body still prints without supports.

Wheel flavours: `spoke` (retro five-spoke) and `hex` (cyber hex dish) are V-grooves. `mesh`, `turbo`, `dish`, `petal`, `six` (six straight spokes) and `eight` (eight straight spokes) are pocketed faces whose walls lean about 50°. All eight share one profile, tread, axle and fit, print face-down with no support, and fit any car; the showcase's wheel picker swaps between them (`WHEEL_STYLES`). `six` and `eight` pass the print check at every wheel size in the collection and are not test-printed.

Engraved details use `pocket()`, which leans every recess wall about 51° so windows, intakes and lenses add no overhang and no thin lip. The leaning walls eat into the opening, so draw no recess narrower than 3.2 mm on the master drawing (2.3 mm in print); anything smaller is a raised block, described below. Details go in three groups, `glass`, `accent` (trim and light bars) and `lamp` (tail lamps and any lamp in a second colour), and each group is its own colour piece in the showcase. On a sloping surface such as a windscreen, pass `lean_z(corners, lean)` and the same lean angle to `engrave(group, 'z', ...)`: the recess is then cut square to the surface instead of straight down, which keeps a full wall at its edges. Keep the lean under 40°.

Body shells from 3DJ CAD: every car keeps its body solids (lower body, cabin, cladding, bumpers and any wing, pod or scoop) in a [3DJ](https://www.3dj.app) script, `cars/<name>/src/<name>-shell.3dj.js`, built with the shared kit in [`shell-kit.3dj.js`](shell-kit.3dj.js). The kit crosses the car's three flat views into one B-Rep solid, then gives it an automotive underside: below one sill line that runs right round the car, the rockers tuck in, the nose and tail valances rake back, and the corners are mitred between the two. Every lean is steeper than 50° from the bed, so the body still prints flat with no supports. `python3 scripts/shell_3dj.py <name>` prints the script to build in 3DJ; the per-part solids it exports are kept in `cars/<name>/src/shell/`, with a STEP copy in `exports/`. The script, the solids and the STEP are all at master size. `shell()` in `garage.py` loads those solids, the build shrinks them by `SCALE` and then cuts the wheel and axle system into them, so a shell holds styling only and no fit values.

Lower cladding comes from the same kit, and so do the bumpers. The moves were picked from SketchMonkey concept sketches of the seven cars, keeping the ones that print flat with no supports. The kit and the shell scripts work at master size; the sizes below are the printed ones, 0.72 of what the scripts say.

- **Cladding.** One band right round the car, 1.0 mm proud, that reads as rocker panels along the flanks, a chin under the nose and a valance under the tail. It takes the same undercut as the body, and its top slopes back to the body over 1.2 mm, so there is no ledge. A car passes it to the build as `c.clad`; the arch flares grow out of it. With `c.clad_trim = True` (the cyberpunk cars) the cladding and the flares take the bumper colour in the showcase, like an off-roader's armour. With `c.clad_top = True` (Touge) the band stays out of the paint and shows in the roof colour, for a two-tone lower half.
- **Floating bumpers.** A bar 1.2 mm proud that wraps 3.2 mm round each corner, with a 0.6 mm chamfer on its top edge. With a `lift` it sits above the chin instead of on the bed: its underside leans out from the body over 1.9 mm, about 52° from the bed, so a shadow line runs between the bar and the chin and it still prints without supports. A car passes the bars to the build as `c.trim`; the showcase colours them like the hubs, and a flare stops at a bar instead of climbing over or under it.
- **Chin vents.** Notches through the cladding under the nose, open to the bed, each narrowing to 1.3 mm at its roof with sides steeper than 50° (Dart and Vektor as an air dam, Hexa as skid-plate ribs). Leave at least 1.7 mm of chin between two vents.

All of it is part of the body print. Arch flares stay rooted in the body all the way down a tucked rocker, so no slot or knife edge is left on the first layers. Where a bumper's underside crosses the cladding at a body corner, four faces meet in one point; `tm()` in `garage.py` welds the rounding-error vertices a union can leave there, so the exported body stays one closed shell.

Station lofts in 3DJ: Boxer 73, Wangan GT and Origami are not three-view bodies. Their shells call `stations()` from the kit, which lofts one solid through cross-sections along the car. A station is `[x, half]`, where `half` is half the section from the sill up to the crown; every station of one loft has the same number of points, and no point lies on the centre line. This is what gives those cars wings, a waist and haunches in one surface.

Small details come from the kit too, all of them part of the body print: `mirrors()`, `handles()`, `block()` and the other `brick` shapes (a convex outline with every edge broken), `plinth()` for skirts and steps, `lipRing()` for lips and splitters that lie on the bed, and `pipe()` for exhausts, with `onBed()` to set a pipe down on the bed. A car hands each one to the build with `c.detail(solid, colour)`, where the colour is `paint`, `top` (the second colour) or `trim`. Details are joined on after the windows and lamps are made, so they cover them instead of bending them. To cut a recess into a detail, such as an exhaust bore or a mirror's lens, name that solid: `engrave('glass', 'x', shapes, -1, over=sh['tips'])` cuts into it and nothing else.

Raised details: `c.raised(colour, axis, shapes, sign, h)` stands a block proud of the skin, for lamps, light bars, stripes and slats. Each shape is the outline of the block's front face, drawn the way an engraving is; the sides slope out to the skin and the underside slopes at 51° so it prints without supports. For axis `'z'`, `sign` is the lean of the slope in degrees. `colour` is an inlay group, `'paint'`, `'top'` or `'trim'`, and `over=` stands the block on one detail solid instead of the skin. The default height is 1.0 on the master drawing, 0.7 mm in print.

No thin cuts: doors, bonnets, lids and hatches have no shut lines, and there are no small vent slots. Slicing the cars showed why. At this size a groove about 1 mm wide is two or three passes of a 0.4 mm nozzle, and on a gentle slope it gets lost between the 0.2 mm layer steps. A recess is for something big and dark: a window, an intake, a lens.

Names to avoid in a shell script: 3DJ already declares some short names in the script scope, `rect` among them, and a shell that declares one again does not build. `python3 scripts/shell_3dj.py <name> --compact` leaves out the kit functions a car does not use, which keeps the script well under the connector's size limit.

Lofted bodies: `loft()`, `station()` and `deck_station()` build a low-poly body from cross-sections along the car (45° rocker tuck, body-side crease, tumblehome, shoulder chamfer, glasshouse). An end with a raised valance automatically gets a 45° chamfer underneath. `drop_slivers()` removes zero-volume boolean debris. These are shape helpers only; they hold no fit values.

Build everything with `python3 scripts/build.py` from the repository root. `scripts/print_check.py` writes the digital print-check evidence for named cars, or for the add-ons with `--addons`, and `scripts/addon_fit.py` sets every add-on on every roof and reports any that touches the car.

## Rules

- **One source of truth.** If a value appears in a car's source, it is included from here, not typed again.
- **Change it here, re-check everywhere.** A change to a shared value means every car that uses it goes back through the print check.
- **Tested means printed.** A clearance is only called tested after a coupon was printed and the wheel spun freely. Log it in the table below. Until then it is a starting value and is labelled that way.
- **No loose wheels.** A wheel is always one piece with its axle and its twin. At die-cast size that piece is itself a small part when it is pulled out, so the cars are for children of three and over. See [`../docs/design-rules.md`](../docs/design-rules.md).

## Clearance log

Each row is one physical test print of `test-prints/bearing-coupon.stl` or of a car. A value with no row here is untested.

| Date | Printer | Material | Nozzle (mm) | Layer (mm) | Axle type | Clearance (mm) | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| | | | | | | | |

Result is one of `spins freely`, `spins after breaking in`, `fused`, or `too loose`.

## Snap log

Each row is one station of `test-prints/snap-coupon.stl`, or one car, tried with a real wheelset.

| Date | Printer | Material | Snap (mm) | Goes in | Pull on one wheel | Clip after five times in and out |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

Goes in: `thumb push`, `too hard`, or `falls in`. Pull on one wheel: `holds a firm pull`, `comes out with effort`, or `comes out easily`. Clip: `sound`, `white line`, or `cracked`.

## Maker's mark

Every body carries "designed by neuralDEEP.net" in its underside, 0.4 mm deep, between the axles. `Car.build()` in [`garage.py`](garage.py) cuts it from the outlines in [`mark.json`](mark.json), which [`../scripts/make_mark.py`](../scripts/make_mark.py) draws from Poppins Bold (SIL Open Font License). The print check leaves the mark out of its wall and overhang figures and says so in each evidence file.
