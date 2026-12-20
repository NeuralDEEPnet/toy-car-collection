// Pebble: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py pebble` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 6, { min: 3, max: 10, step: 0.2, unit: "mm" });
const bumperH = Param.number("Bumper height", 10, { min: 4, max: 14, step: 0.2, unit: "mm" });
const bumperLift = Param.number("Bumper lift", 4.4, { min: 0, max: 8, step: 0.2, unit: "mm" });

// @kit

const ZB = 5.4;
const side = [[-46, 5.4], [46, 5.4], [46, 21], [44.5, 28], [37.5, 45], [32, 47.5], [-39, 47.5], [-44.5, 44], [-46, 30]];
const plan = [[-46, 19.5], [-42, 22], [41.5, 22], [44.5, 19.5], [46, 15]];
const front = [[22, 5.4], [22, 29], [19, 44], [15, 47.5]];
const full = lowerBody(side, plan, front, ZB);
const base = full.intersect(box(400, 400, 29.5));                          // two-tone split at the waist
const top = full.intersect(box(400, 400, 100).translateZ(29.5));
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const clad = cladding(side, plan, front, ZB, cladH);
return [
  { name: "base", shape: base, color: "#7fa39a" },
  { name: "top", shape: top, color: "#efe8d8" },
  { name: "cladding", shape: clad, color: "#7fa39a" },
  { name: "bumper-front", shape: bumperFront, color: "#efe8d8" },
  { name: "bumper-rear", shape: bumperRear, color: "#efe8d8" },
];
