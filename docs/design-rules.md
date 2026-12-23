# Design rules

The rules every car follows. They keep the collection safe for kids, reliable to print, and recognisable as one family.

The numbers here are starting targets for a 0.4 mm nozzle. They are design guidance, not a safety certification. Tighten them when test prints show the need.

## Kid safety

### No sharp edges

- Break every outside edge and corner with a chamfer or fillet of at least 0.8 mm. Low-poly facets are welcome, knife edges and points are not.
- No spikes, fins, spoilers, or antennas thinner than 3 mm. Thin features snap and leave a sharp stub.
- Check the underside too. The first layer can leave a hard lip, so chamfer the bottom edge.

### No small detachable parts

- A part is a choking hazard for children under three if it fits inside the small parts test cylinder, which is 31.7 mm across and up to 57.1 mm deep. A toy car wheel always fits, so **a wheel never comes off on its own**: it is one piece with its axle and with the wheel on the other end.
- Wheelsets snap into the body from below, with the snap-in bearing from [`../shared/`](../shared/). A snap is a spring, and a spring can be undone, so three things have to hold:
  - a loose wheelset does not fit the small parts cylinder in any position (`scripts/build.py` checks this for every car and writes it into the evidence),
  - the axle is thick enough that a wheel does not break off it: 9 mm, with a filleted joint,
  - the snap survives a firm pull on one wheel in the physical check. If a child can pull it out, tighten `SNAP` in `shared/` or glue the clip shut as described there.
- No glued-on details, no loose accessories, no removable drivers or cargo.
- The finished car must not fit inside that cylinder either, in any orientation. The simple way to guarantee it is a car at least 66 mm long, which is longer than the cylinder's longest diagonal.

### Sturdy walls

- Body walls are at least 1.6 mm thick, and at least 2 mm around axles and wheel arches.
- Fill windows in as solid facets instead of leaving thin pillars. If a pillar is part of the look, make it at least 3 mm thick.
- Model bodies solid and let the slicer hollow them with lightning infill under a 3-wall skin ([`print-settings.md`](print-settings.md)). Do not model thin shells: an inner wall costs more filament than it saves and leaves edges to crack. The car should survive a drop from table height onto a hard floor.

## Wheels and axles

- Use the wheel and axle system in [`../shared/`](../shared/). Do not redefine it inside a car.
- Clearances come from the tested values there. An untested clearance is a guess and is labelled as one.
- Leave room in the wheel arch for a wheel that wobbles a little. A wheel that rubs the arch does not spin.
- Keep the first layer away from fusing a print-in-place wheel to the body: chamfer the bottom edge of the wheel and of the arch.
- All four wheels touch the ground together, and the body clears the floor.

## Printability

- Every car prints without supports, flat side down.
- Keep overhangs steeper than 45° from horizontal. A face at exactly 45° reads as an overhang in the print check, so aim for 47° or more. Keep bridges under 10 mm and anchored on both sides.
- No feature thinner than two nozzle widths.
- The car fits a 180 × 180 mm bed with room to spare.

## Family look

- **Low-poly.** Flat facets and clear planes, with as few faces as still read as the car.
- **Two style lines.** Retro cars borrow rounded, friendly silhouettes from classic eras. Cyber cars use wedges, hard creases, and light bars.
- **Shared stance.** The same scale, the same wheel family, and the same ride height logic, so any two cars look right side by side.
- **Tucked underside.** The lower body leans in below a sill line, along the rockers and under the nose and tail, the way a real car's does. Keep every one of those faces steeper than 45° so the body still prints without supports.
- **Cladding and floating bumpers.** A low band of cladding links the arch flares into rocker panels, a chin and a rear valance, and a slim bumper bar floats above the chin on a shadow line. Keep the band and the bars at least 1.4 mm proud with sloped tops, lean the underside of a floating bar steeper than 45°, and keep chin vents open to the bed with at least 2.4 mm of chin between them, so nothing is thin, sharp or needs supports.
- **Original designs.** Cars are inspired by eras and genres, not copies of real production models, logos, or badges.
- **Colour.** Each car lists suggested filament colours in its `car.json`, drawn from one collection palette.
