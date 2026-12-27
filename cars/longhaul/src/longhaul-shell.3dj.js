// Long Haul: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py longhaul` prints this file with the shared kit folded in, ready to build.
// A long-nose big rig on three wheelsets: a long bonnet, a tall sleeper cab, twin stacks and a ribbed freight box.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.4, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });

// @kit

const ZB = 5.4;
const side = [[-82, ZB], [80, ZB], [82, 10], [82, 26], [78, 29], [46, 31], [-82, 26]];
const plan = [[-82, 20], [-80, 22], [74, 22], [82, 17]];
const front = [[22, ZB], [22, 27], [18, 32]];
// the rig is longer than the kit's threeView reaches, so it crosses its own views
const long = (s, p, f) => sideSolid(s, -30, 30).intersect(planSolid(mirrorY(p), -5, 120), frontSolid(mirrorU(f), -100, 100));
const chassis = long(side, plan, front).intersect(tub(outlineAt(side, plan, front, ZB + sillH), ZB));
const cab = threeView([[50, 28], [42, 50], [34, 54], [14, 54], [14, 24], [50, 24]], [[13, 21], [51, 21]], [[21.4, 24], [17, 54]]);
const freight = long([[-82, 24], [8, 24], [8, 52], [5, 55], [-79, 55], [-82, 52]], [[-83, 22], [9, 22]], [[22, 22], [22, 52], [19, 55]]);
const stacks = pair((s) => planBrick([[9, s * 15], [11, s * 13], [15, s * 15], [15, s * 19], [11, s * 20.4], [9, s * 19]], 24, 62, 1.2));
const tanks = pair((s) => plinth([[16, s * 18], [38, s * 18], [36, s * 25], [18, s * 25]], ZB, 18, 2.4));
const bumper = plinth([[74, -23], [83, -21], [86, -15], [86, 15], [83, 21], [74, 23]], ZB, 13, 1.6);
return [
  { name: "base", shape: chassis, color: "#1f5fbf" },
  { name: "cab", shape: cab, color: "#1f5fbf" },
  { name: "freight", shape: freight, color: "#c9c7c1" },
  { name: "stacks", shape: stacks, color: "#c9c7c1" },
  { name: "tanks", shape: tanks, color: "#c9c7c1" },
  { name: "bumper", shape: bumper, color: "#c9c7c1" },
  { name: "mirrors", shape: mirrors(40, 16, 26.4, 37, 8, 4.6), color: "#1c1d20" },
];
