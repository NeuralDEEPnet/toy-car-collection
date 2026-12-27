// Kaido: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py kaido` prints this file with the shared kit folded in, ready to build.
// An extreme street-tuner coupe: a long low wedge nose, box flares, a shovel splitter, twin tail stacks and a tower wing.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.4, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });

// @kit

const ZB = 5.4;
const side = [[-50, ZB], [53, ZB], [55, 9], [54, 14], [40, 22.6], [28, 24], [16, 25], [-50, 25]];
const plan = [[-50, 19.5], [-47, 21.5], [40, 21.5], [50, 19], [55, 15]];
const front = [[21.5, ZB], [21.5, 20], [19, 26]];
const base = lowerBody(side, plan, front, ZB);
const cabin = threeView([[18, 23.5], [3, 36], [-15, 36], [-34, 23.5]], [[-35, 17.5], [19, 17.5]], [[17.8, 22], [13.6, 36]]);
const flares = [29, -28].map((xa) => pair((s) =>
  plinth([[xa - 16, s * 19], [xa + 16, s * 19], [xa + 13, s * 24], [xa - 13, s * 24]], ZB, 23, 2.2))).reduce((a, b) => a.add(b));
const splitter = plinth([[44, -23], [55, -20], [59, -12], [59, 12], [55, 20], [44, 23]], ZB, 9.4, 1.4);
const skirts = pair((s) => plinth([[-13, s * 19], [14, s * 19], [13, s * 24], [-12, s * 24]], ZB, 9.6));
// twin stacks: each leans back and up from the tail, its underside steeper than 60 degrees
const stacks = pair((s) => sideBrick([[-44, ZB], [-50, ZB], [-56, 33], [-56, 36], [-50, 36], [-44, 17]], s > 0 ? 7 : -14, s > 0 ? 14 : -7, 1.1));
// tower wing: one solid wall with three pointed openings through it, so nothing bridges
const wingHole = (y) => frontSolid([[y - 4, 26], [y + 4, 26], [y + 4, 33], [y, 37.4], [y - 4, 33]], -60, -30);
const wing = [-10.4, 0, 10.4].reduce((w, y) => w.subtract(wingHole(y)),
  sideSolid([[-39, 23], [-47, 41], [-47, 43], [-41, 43], [-35, 30], [-34, 23]], -20, 20));
return [
  { name: "base", shape: base, color: "#6b2fa0" },
  { name: "cabin", shape: cabin, color: "#6b2fa0" },
  { name: "flares", shape: flares, color: "#6b2fa0" },
  { name: "splitter", shape: splitter, color: "#f2c230" },
  { name: "skirts", shape: skirts, color: "#f2c230" },
  { name: "stacks", shape: stacks, color: "#c9c7c1" },
  { name: "wing", shape: wing, color: "#f2c230" },
  { name: "mirrors", shape: mirrors(12, 13, 23, 26.5, 3.8, 4.4), color: "#f2c230" },
];
