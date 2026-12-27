// Apex: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py apex` prints this file with the shared kit folded in, ready to build.
// A time-attack hatch: box flares, a deep splitter with end fences, nose canards, a diffuser and a giant wing.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.4, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });

// @kit

const ZB = 5.4;
const side = [[-46, ZB], [49, ZB], [51, 11], [50, 16], [36, 23.6], [18, 26], [-46, 27]];
const plan = [[-46, 19], [-43, 21.5], [40, 21.5], [48, 19], [51, 15]];
const front = [[21.5, ZB], [21.5, 21], [18.6, 28]];
const base = lowerBody(side, plan, front, ZB);
const cabin = threeView([[20, 24], [6, 38], [-24, 38], [-44, 25]], [[-45, 18], [21, 18]], [[18.4, 22], [13.4, 38]]);
const flares = [28, -26].map((xa) => pair((s) =>
  plinth([[xa - 16, s * 19], [xa + 16, s * 19], [xa + 13, s * 24], [xa - 13, s * 24]], ZB, 23, 2.2))).reduce((a, b) => a.add(b));
const splitter = plinth([[40, -24], [56, -22], [58, -17], [58, 17], [56, 22], [40, 24]], ZB, 8.6, 1.2)
  .add(pair((s) => plinth([[45, s * 20], [56, s * 20], [56, s * 23], [45, s * 23.6]], ZB, 15, 1.1)));
const canards = pair((s) => frontBrick(across(s, [[16, 10], [24, 19.6], [24, 21.4], [16, 21.4]]), 43, 47));
const skirts = pair((s) => plinth([[-13, s * 19], [14, s * 19], [13, s * 24], [-12, s * 24]], ZB, 9.6));
const diffuser = [-10, 0, 10].reduce((d, y) => d.add(plinth([[-51, y - 1.8], [-42, y - 1.8], [-42, y + 1.8], [-51, y + 1.8]], ZB, 12, 1.2)),
  plinth([[-49, -16], [-42, -16], [-42, 16], [-49, 16]], ZB, 8.4));
const wingHole = (y) => frontSolid([[y - 4.2, 29], [y + 4.2, 29], [y + 4.2, 36], [y, 40.6], [y - 4.2, 36]], -60, -30);
const wing = [-10.8, 0, 10.8].reduce((w, y) => w.subtract(wingHole(y)),
  sideSolid([[-42, 25], [-49, 42], [-49, 46], [-41, 46], [-36, 36], [-36, 25]], -21, 21));
const fences = pair((s) => sideBrick([[-44, 25], [-52, 43], [-52, 47], [-49, 49], [-39, 49], [-35, 38], [-35, 25]], s > 0 ? 19.4 : -24.4, s > 0 ? 24.4 : -19.4, 1.2))
  .subtract(box(70, 38.8, 40).translate(-45, 0, 8));
return [
  { name: "base", shape: base, color: "#e8e6df" },
  { name: "cabin", shape: cabin, color: "#e8e6df" },
  { name: "flares", shape: flares, color: "#e8e6df" },
  { name: "splitter", shape: splitter, color: "#c8322b" },
  { name: "canards", shape: canards, color: "#c8322b" },
  { name: "skirts", shape: skirts, color: "#c8322b" },
  { name: "diffuser", shape: diffuser, color: "#1c1d20" },
  { name: "wing", shape: wing, color: "#1c1d20" },
  { name: "fences", shape: fences, color: "#c8322b" },
  { name: "mirrors", shape: mirrors(13, 14, 23.4, 27.5, 3.8, 4.4), color: "#c8322b" },
];
