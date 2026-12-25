// Mesa: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py mesa` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.8, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3.2, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3.2, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 6, { min: 3, max: 10, step: 0.2, unit: "mm" });
const bumperH = Param.number("Bumper height", 9.6, { min: 4, max: 14, step: 0.2, unit: "mm" });
const bumperLift = Param.number("Bumper lift", 4.4, { min: 0, max: 8, step: 0.2, unit: "mm" });

// @kit

// A cyberpunk pickup: a faceted bonnet, an upright armoured cab, an open load bed, and a sail panel on each side that
// runs from the cab roof down to the bed rail (it stands on the bed floor, so nothing overhangs).
const ZB = 5.4;
const side = [[-49, 5.4], [49, 5.4], [49, 21], [47, 25.4], [42, 28], [13, 29.6], [-10, 31], [-49, 31]];
const plan = [[-49, 20], [-46, 22], [43, 22], [47, 20], [49, 16.5]];
const front = [[22, 5.4], [22, 28], [20.8, 29.2], [15, 31]];
const base = lowerBody(side, plan, front, ZB).subtract(box(32.5, 37, 40).translate(-29.75, 0, 26.6));   // open load bed
const top = threeView([[13, 28.5], [5, 41], [-8, 41], [-12.5, 30]], [[-13, 18.8], [14, 18.8]], [[18.8, 27], [16.2, 41]]);
const sailSide = sideSolid([[-10, 26], [-8.4, 40.6], [-11.5, 40.6], [-28, 30.4], [-28, 26]], -30, 30);
const slab = [[15.8, 26], [21.6, 26], [21.2, 30], [17.4, 40.6], [14.6, 40.6]];
const sails = sailSide.intersect(frontSolid(slab, -40, 0).add(frontSolid(slab.map(([y, z]) => [-y, z]).reverse(), -40, 0)));
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const clad = cladding(side, plan, front, ZB, cladH);
// details: camera mirrors, door handles, a power dome, a bull bar with a winch, a toolbox and a spare wheel in the bed,
// cargo rails along the bed and a step under the doors
const dome = loft([polygon([[15.4, -9.4], [40, -8.6], [40, 8.6], [15.4, 9.4]]), polygon([[18, -7.4], [36.4, -6.6], [36.4, 6.6], [18, 7.4]])], [27, 31.8]);
const bull = pair((s) => block(43, 52, s * 9, s * 12.4, ZB, 22.8)).add(block(43, 51.4, -9.6, 9.6, ZB, 15));
const toolbox = block(-23, -14.4, -13.4, 13.4, 25.6, 33.6);
const wheel = planBrick(Array.from({ length: 14 }, (_, i) => [-35 + 8.6 * Math.cos((i * Math.PI) / 7), 8.6 * Math.sin((i * Math.PI) / 7)]), 25.6, 31.6, 1.2);
const hook = block(48, 53, -3.6, 3.6, ZB, 10.6);
const rails = pair((s) => block(-46.6, -29.6, s * 18.8, s * 21.9, 29.4, 33.4));
const steps = pair((s) => plinth([[-12, s * 19], [12, s * 19], [12, s * 23.6], [11, s * 24.1], [-11, s * 24.1], [-12, s * 23.6]], ZB, 9.2));
return [
  { name: "base", shape: base, color: "#c7641e" },
  { name: "top", shape: top, color: "#c7641e" },
  { name: "sails", shape: sails, color: "#1c1d20" },
  { name: "cladding", shape: clad, color: "#1c1d20" },
  { name: "bumper-front", shape: bumperFront, color: "#1c1d20" },
  { name: "bumper-rear", shape: bumperRear, color: "#1c1d20" },
  { name: "mirrors", shape: mirrors(9.8, 16, 24, 31, 4.8, 4.6), color: "#1c1d20" },
  { name: "handles", shape: handles(-3.8, 22, 22.2), color: "#1c1d20" },
  { name: "dome", shape: dome, color: "#1c1d20" },
  { name: "bull", shape: bull, color: "#1c1d20" },
  { name: "toolbox", shape: toolbox, color: "#1c1d20" },
  { name: "spare", shape: wheel, color: "#1c1d20" },
  { name: "hook", shape: hook, color: "#c7641e" },
  { name: "rails", shape: rails, color: "#1c1d20" },
  { name: "steps", shape: steps, color: "#1c1d20" },
];
