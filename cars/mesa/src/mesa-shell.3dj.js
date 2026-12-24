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
return [
  { name: "base", shape: base, color: "#c7641e" },
  { name: "top", shape: top, color: "#c7641e" },
  { name: "sails", shape: sails, color: "#1c1d20" },
  { name: "cladding", shape: clad, color: "#1c1d20" },
  { name: "bumper-front", shape: bumperFront, color: "#1c1d20" },
  { name: "bumper-rear", shape: bumperRear, color: "#1c1d20" },
];
