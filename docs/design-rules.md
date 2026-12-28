# Design rules

The rules every car follows. They keep the collection safe for kids, reliable to print, and recognisable as one family.

The numbers here are starting targets for a 0.4 mm nozzle, and they are printed sizes. The cars are drawn at a master size of about 100 mm and printed at 0.72 of it, so a styling feature on the drawing has to be 1.4 times the number given here. They are design guidance, not a safety certification. Tighten them when test prints show the need.

**The cars are for children of three and over.** They are the size of common die-cast cars, and at that size some parts are small parts. The section on small parts below says which, and what to do about it.

## Kid safety

### No sharp edges

- Break every outside edge and corner with a chamfer or fillet. The target is 0.6 mm or more, which is 0.8 mm on the master drawing. Low-poly facets are welcome, knife edges and points are not. The smallest trim pieces, such as sills and roof rails, carry chamfers of 0.3 to 0.4 mm at this size, about what a 0.4 mm nozzle rounds off by itself, so the touch test in the print check decides.
- No spikes, fins, spoilers, or antennas thinner than 3 mm. Thin features snap and leave a sharp stub. A fin is drawn 4.2 mm thick or more on the master drawing.
- Check the underside too. The first layer can leave a hard lip, so chamfer the bottom edge.

### Small parts

A part is a choking hazard for children under three if it fits inside the small parts test cylinder, which is 31.7 mm across and 25.4 to 57.1 mm deep.

- **A wheel never comes off on its own.** It is one piece with its axle and with the wheel on the other end. The axle is 7 mm thick with a filleted joint, as thick as the lowest bonnet allows, so that a wheel does not break off it.
- **The car is not a small part.** The finished car must not fit inside the cylinder in any orientation. The simple way to guarantee it is a car at least 66 mm long, which is longer than the cylinder's longest diagonal. The shortest car here is 70.1 mm.
- **A wheelset is a small part at this size.** Wheelsets snap into the body from below, with the snap-in bearing from [`../shared/`](../shared/). A snap is a spring, and a spring can be undone. On the first cars, at about 100 mm, a loose wheelset was too long for the cylinder. At die-cast size it is 34 to 37 mm long and fits. `scripts/build.py` checks this for every car and writes the answer into the evidence.
- **So is every roof add-on.** The twelve add-ons are between 18 and 51 mm on their longest side and all fit the cylinder.
- **What follows.** The cars are for children of three and over, like shop-bought die-cast cars, and every car page and the showcase say so. An adult snaps the wheelsets in and checks in the physical check how hard they are to pull out. For a car that a child under three could get hold of, glue the wheelsets in as described in [`../shared/`](../shared/) and leave the add-ons off.
- **Details stay on the body.** Mirrors, handles, lamps, lips and exhausts are part of the body print, never separate pieces. Keep them chunky: a part that stands clear of the body is at least 1.6 mm thick in print with broken edges, a mirror is a solid block with a leaning underside, and a lip or an exhaust lies on the print bed.
- No glued-on details, no loose accessories other than the roof add-ons, no removable drivers or cargo.

### See-through cars

Some cars also come with an open cabin ([`../shared/cabin.py`](../shared/cabin.py)): the car's own roof, side windows cut open, and a modelled interior.

- **The interior is part of the body print.** Seats, robots, posts and cargo stand on the cabin floor. Nothing is loose.
- **The opening is the side window itself.** Each cut takes its outline from the car's black side glass. Its flat top is a bridge, so the body reads `review` until a test print shows it is clean.
- **Columns carry the ceiling.** Columns flare into it at 47° or steeper, so the flat spans left are short. A low box covers each spring clip, and a column carries the add-on socket where it reaches into the cabin.
- **Pillars between windows** are about 3 mm wide, and the walls round the cabin start from 1.6 mm.

### Sturdy walls

- Body walls are at least 1.6 mm thick. Two places are thinner because a low bonnet leaves no more room, and both are set in [`../shared/`](../shared/): the body over a clip's air pocket is at least 1.2 mm, which is six layers, and the skin that carries a wheel-arch opening is 1.6 mm.
- Fill windows in as solid facets instead of leaving thin pillars. If a pillar is part of the look, make it at least 3 mm thick.
- Model bodies solid and let the slicer hollow them with lightning infill under a 3-wall skin ([`print-settings.md`](print-settings.md)). Do not model thin shells: an inner wall costs more filament than it saves and leaves edges to crack. The car should survive a drop from table height onto a hard floor.

## Wheels and axles

- Use the wheel and axle system in [`../shared/`](../shared/). Do not redefine it inside a car.
- Clearances come from the tested values there. An untested clearance is a guess and is labelled as one.
- Leave room in the wheel arch for a wheel that wobbles a little. A wheel that rubs the arch does not spin.
- Keep the first layer away from fusing a print-in-place wheel to the body: chamfer the bottom edge of the wheel and of the arch.
- All four wheels touch the ground together, and the body clears the floor.

- **Monster trucks use the big wheelset** (`MONSTER` in [`../shared/garage.py`](../shared/garage.py)): 24 mm wheels, 8 mm tyres and 56 mm over the wheel faces, on the same axle, bearing, clip and clearances as every other car. A loose big wheelset is too large for the small parts cylinder.
- **The giant-wheel trucks** (`GIANT` in the same file) go further: 30 mm wheels, 11.5 mm tyres with deep paddles and 70 mm over the wheel faces. They stand on the lifted frame in [`../shared/monster.py`](../shared/monster.py) with 11 mm of air under it. Horns, teeth, fangs and wing fingers stay at least 3 mm thick where they stand free and end blunt.

- **Normal cars fit track.** No normal car is wider than 32 mm, mirrors included, or longer than 80 mm, and its nose and tail clear a loop. The build does this and `scripts/track_fit.py` checks it. See [track fit](track-fit.md).
- **Monster trucks steer.** Press one side and they turn that way. See [steering trucks](steering.md).

## Printability

- Every car prints without supports, flat side down.
- Keep overhangs steeper than 45° from horizontal. A face at exactly 45° reads as an overhang in the print check, so aim for 47° or more. Keep bridges under 10 mm and anchored on both sides. The print check counts a bridge as overhang, so a low car with capped clip pockets reads `review` until a test print shows its bridges are clean.
- No feature thinner than two nozzle widths, 0.8 mm. A raised detail has to be at least 1.1 mm wide on the master drawing to print. A recess needs far more, at least 3.2 mm on the master drawing (2.3 mm in print), because its walls lean in.
- The car fits a 180 × 180 mm bed with room to spare.

## Family look

- **Low-poly.** Flat facets and clear planes, with as few faces as still read as the car. The one exception is a retro car whose classic is all curves, such as the Wangan GT: it uses many narrow facets so it reads smooth.
- **Two style lines.** Retro cars are tributes to well-known classics: each one has to be recognizable at 70 mm long from its silhouette, its proportions, its glasshouse and the shapes of its lamps, nose and tail, not from its colour. Cyberpunk cars keep their kind of car readable (fastback, bus, pickup, wedge, racer, rover, shuttle) and add armour cladding, slit glass, squared arches and light bars.
- **Bold originals.** Street tuners exaggerate splitters, flares, wings and tail stacks. Monster trucks sit high on big wheels. All of it stays chunky: stacks, wing walls and teeth are solid, thick and blunt, and openings in a wing or roll bar are pointed so nothing bridges.
- **Shared stance.** The same scale (`SCALE` in [`../shared/`](../shared/)), the same wheel family, and the same ride height logic, so any two cars look right side by side.
- **Tucked underside.** The lower body leans in below a sill line, along the rockers and under the nose and tail, the way a real car's does. Keep every one of those faces steeper than 45° so the body still prints without supports.
- **Cladding and floating bumpers.** A low band of cladding links the arch flares into rocker panels, a chin and a rear valance, and a slim bumper bar floats above the chin on a shadow line. Keep the band and the bars at least 1.0 mm proud with sloped tops, lean the underside of a floating bar steeper than 45°, and keep chin vents open to the bed with at least 1.7 mm of chin between them, so nothing is thin, sharp or needs supports.
- **Details that read at this size.** See also [`detailing.md`](detailing.md). Fewer, bigger details beat many small ones, and raised beats cut. Lamps, light bars, stripes and slats stand 0.5 to 1 mm proud of the body. No thin cut lines: no door, bonnet, lid or hatch lines and no small vent slots, because they close up or print ragged at this size. Cut only what is big and dark, such as windows, intakes and lenses. Retro cars get the mirrors, lips and tail pipes their classics had; cyberpunk cars get camera mirrors, splitters, thrusters, bull bars, roof rails and lit intakes.
- **No names, no logos.** A retro car may echo the shape of a real classic closely enough to be recognized. It never carries a brand name, a model name, a logo or a badge: not on the model, and not in a file, a page or a commit. Car names stay generic. The cyberpunk cars are original designs.
- **Colour.** Each car lists suggested filament colours in its `car.json`: paint, roof, trim, lamps, glass, hubs and tyres. Retro cars use the colours their classics are known for. Cyberpunk cars use dark or flat body colours with one neon trim colour and one lamp colour.
