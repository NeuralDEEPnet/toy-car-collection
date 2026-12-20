// Comet: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py comet` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 3.8, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 5.6, { min: 3, max: 10, step: 0.2, unit: "mm" });
const bumperH = Param.number("Bumper height", 9, { min: 4, max: 14, step: 0.2, unit: "mm" });
const bumperLift = Param.number("Bumper lift", 4, { min: 0, max: 8, step: 0.2, unit: "mm" });

// @kit

const ZB = 5.4;
const side = [[-49, 5.4], [49, 5.4], [49, 15], [47.5, 22], [44, 26.6], [10, 28], [-30, 28], [-46, 27.4], [-49, 22.5], [-48.4, 12]];
const plan = [[-49, 18.5], [-45, 22], [43, 22], [47, 20], [49, 16.5]];
const front = [[22, 5.4], [22, 26.5], [20.6, 27.6], [15, 28.2]];
const base = lowerBody(side, plan, front, ZB);
const top = threeView([[9, 27], [-2, 38.6], [-21, 38.6], [-45, 27.2]], [[-46, 16.5], [-20, 18.6], [10, 18.6]], [[18.6, 26], [14.6, 38.6]]);
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const clad = cladding(side, plan, front, ZB, cladH);
return [
  { name: "base", shape: base, color: "#8e2f2c" },
  { name: "top", shape: top, color: "#8e2f2c" },
  { name: "cladding", shape: clad, color: "#8e2f2c" },
  { name: "bumper-front", shape: bumperFront, color: "#c9c7c1" },
  { name: "bumper-rear", shape: bumperRear, color: "#c9c7c1" },
];
