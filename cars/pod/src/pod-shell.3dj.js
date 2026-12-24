// Pod: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py pod` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 6.4, { min: 3, max: 10, step: 0.2, unit: "mm" });

// @kit

// A cyberpunk shuttle: a capsule that is the same at both ends, with a flat face at each end for a ring of light,
// and a door module in a second colour that wraps over the roof in the middle.
const ZB = 5.4;
const side = [[-47, 5.4], [47, 5.4], [47, 30], [45, 38], [40, 42.6], [32, 44.6], [-32, 44.6], [-40, 42.6], [-45, 38], [-47, 30]];
const plan = [[-47, 15], [-44.5, 20.5], [-41, 23], [41, 23], [44.5, 20.5], [47, 15]];
const front = [[23, 5.4], [23, 30], [19.5, 42], [15, 44.6]];
const full = lowerBody(side, plan, front, ZB);
const door = box(18, 400, 100).translateZ(ZB + cladH);
const base = full.subtract(door);
const top = full.intersect(door);
const clad = cladding(side, plan, front, ZB, cladH);
return [
  { name: "base", shape: base, color: "#27407a" },
  { name: "top", shape: top, color: "#e4e6ea" },
  { name: "cladding", shape: clad, color: "#1c2a4d" },
];
