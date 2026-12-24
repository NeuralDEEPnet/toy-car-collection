// Dart: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py dart` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 3.6, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });

// @kit

// A cyberpunk wedge: one line from a razor nose to a square tail, with a dark canopy set on top.
// The bonnet stays just high enough over the front axle for the snap-in clip, then drops to the nose.
const ZB = 5.4;
const side = [[-48, 5.4], [48, 5.4], [48, 10.6], [46.4, 12.6], [37.4, 19.6], [31, 22], [12, 25], [-36, 28.2], [-48, 27.4]];
const plan = [[-48, 19.5], [-45, 22], [40, 22], [45.6, 19], [48, 14.5]];
const front = [[22, 5.4], [22, 25.6], [20.8, 26.8], [15, 28.2]];
const base = lowerBody(side, plan, front, ZB);
const top = threeView([[14, 24.4], [-2, 35.4], [-16, 35.4], [-40, 27.6]], [[-41, 15.5], [-16, 18], [15, 18]], [[18, 24], [14.6, 35.4]]);
return [
  { name: "base", shape: base, color: "#1d1e24" },
  { name: "top", shape: top, color: "#101116" },
];
