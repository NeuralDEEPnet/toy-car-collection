// Stomper: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py stomper` prints this file with the shared kit folded in, ready to build.
// A monster pickup: a tall body over the big wheelsets, a roll bar, twin stacks, a bull bar and bed rails.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.4, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });

// @kit

const ZB = 11.8;
const side = [[-52, ZB], [52, ZB], [55, 18], [55, 39], [50, 44], [28, 46], [-52, 46]];
const plan = [[-52, 20], [-49, 23], [48, 23], [55, 18]];
const front = [[23, ZB], [23, 42], [20, 47]];
const base = lowerBody(side, plan, front, ZB);
const cab = threeView([[24, 44], [13, 60], [-9, 60], [-13, 44]], [[-14, 20], [25, 20]], [[20.4, 44], [16, 60]]);
const rails = pair((s) => block(-52, -22, s * 16, s * 21, 44, 51, 1.2)).add(block(-52, -48, -17, 17, 44, 50, 1.2));
const rollbar = [-9, 9].reduce((r, y) => r.subtract(frontSolid([[y - 6, 45], [y + 6, 45], [y + 6, 49], [y, 55.4], [y - 6, 49]], -40, -10)),
  sideBrick([[-27, 44], [-18, 44], [-18, 59], [-23, 59]], -20, 20, 1.2));
const stacks = pair((s) => planBrick([[-36, s * 11], [-34, s * 9], [-31, s * 11], [-31, s * 15], [-34, s * 16.4], [-36, s * 15]], 44, 62, 1.2));
const bull = pair((s) => block(50, 59, s * 9, s * 14, ZB, 36, 1.4)).add(block(50, 58, -10, 10, ZB, 22, 1.4));
const hitch = block(-57, -50, -5, 5, ZB, 19, 1.2);
return [
  { name: "base", shape: base, color: "#c8322b" },
  { name: "cab", shape: cab, color: "#c8322b" },
  { name: "rails", shape: rails, color: "#1c1d20" },
  { name: "rollbar", shape: rollbar, color: "#1c1d20" },
  { name: "stacks", shape: stacks, color: "#c9c7c1" },
  { name: "bull", shape: bull, color: "#1c1d20" },
  { name: "hitch", shape: hitch, color: "#1c1d20" },
  { name: "mirrors", shape: mirrors(17, 15, 26, 46, 5, 4.8), color: "#1c1d20" },
];
