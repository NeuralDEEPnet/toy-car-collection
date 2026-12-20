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

const ZB = 5.4;
const side = [[-49, 5.4], [49, 5.4], [49, 16], [47.5, 23.5], [44, 27.6], [12, 29], [-10, 31], [-49, 31]];
const plan = [[-49, 20], [-46, 22], [43, 22], [47, 20], [49, 16.5]];
const front = [[22, 5.4], [22, 27.4], [20.8, 28.6], [15, 31]];
const base = lowerBody(side, plan, front, ZB).subtract(box(32.5, 37, 40).translate(-29.75, 0, 26.6));   // open load bed
const top = threeView([[12, 28], [6, 41], [-9, 41], [-11, 30]], [[-12, 18.8], [13, 18.8]], [[18.8, 27], [16, 41]]);
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const clad = cladding(side, plan, front, ZB, cladH);
return [
  { name: "base", shape: base, color: "#b5763f" },
  { name: "top", shape: top, color: "#b5763f" },
  { name: "cladding", shape: clad, color: "#b5763f" },
  { name: "bumper-front", shape: bumperFront, color: "#c9c7c1" },
  { name: "bumper-rear", shape: bumperRear, color: "#c9c7c1" },
];
