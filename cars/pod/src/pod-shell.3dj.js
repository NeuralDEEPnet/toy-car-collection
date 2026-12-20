// Pod: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py pod` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 6.4, { min: 3, max: 10, step: 0.2, unit: "mm" });

// @kit

const ZB = 5.4;
const side = [[-47, 5.4], [47, 5.4], [47, 18], [42, 31], [30, 41], [18, 44], [-30, 44], [-42, 40], [-47, 30]];
const plan = [[-47, 18], [-43, 23], [41.5, 23], [45, 19.5], [47, 14]];
const front = [[23, 5.4], [23, 30], [19.5, 42], [15, 44]];
const full = lowerBody(side, plan, front, ZB);
const base = full.intersect(box(400, 400, 29));                          // two-tone split at the waist
const top = full.intersect(box(400, 400, 100).translateZ(29));
const clad = cladding(side, plan, front, ZB, cladH);
return [
  { name: "base", shape: base, color: "#3f5f7a" },
  { name: "top", shape: top, color: "#dedad1" },
  { name: "cladding", shape: clad, color: "#3f5f7a" },
];
