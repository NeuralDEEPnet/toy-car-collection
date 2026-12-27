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
// details: camera mirrors, layered skirts, a splitter, square thrusters and a shark fin down the engine cover
const sill = outlineAt(side, plan, front, ZB + sillH);
const splitter = lipRing(sill, ZB, 2.4, 2.8).intersect(box(20, 60, 40).translate(51.6, 0, 0));
const skirts = pair((s) => plinth([[-14, s * 17], [15, s * 17], [15, s * 22.4], [13.4, s * 24], [-9, s * 24], [-14, s * 22.8]], ZB, 8.6));
const thrusters = pair((s) => block(-51.6, -43, s * 3.6, s * 12.4, ZB, 14.2));
const fin = sideBrick([[-24, 30], [-40, 35.2], [-46.6, 35.2], [-48, 33], [-46.4, 25], [-24, 25]], -2.1, 2.1);
return [
  { name: "base", shape: base, color: "#1d1e24" },
  { name: "top", shape: top, color: "#101116" },
  { name: "mirrors", shape: mirrors(8.6, 15, 23.8, 26.6, 4.2, 4.8), color: "#1d1e24" },
  { name: "splitter", shape: splitter, color: "#101116" },
  { name: "skirts", shape: skirts, color: "#101116" },
  { name: "thrusters", shape: thrusters, color: "#101116" },
  { name: "fin", shape: fin, color: "#1d1e24" },
];
