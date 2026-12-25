// Pod: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py pod` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 6.4, { min: 3, max: 10, step: 0.2, unit: "mm" });
const bumperH = Param.number("Bumper height", 9.8, { min: 4, max: 14, step: 0.2, unit: "mm" });
const bumperLift = Param.number("Bumper lift", 4.4, { min: 0, max: 8, step: 0.2, unit: "mm" });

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
// details: a bumper at each end, sensor pods on the four roof corners and a step under each door
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const eye = (e, s) => sideBrick([[27, 43], [40, 39], [41, 41], [41, 47.4], [31, 47.4]].map(([x, z]) => [e * x, z]), s > 0 ? 8.6 : -14.6, s > 0 ? 14.6 : -8.6);
const sensors = pair((e) => eye(e, 1).add(eye(e, -1)));
const steps = pair((s) => plinth([[-8.6, s * 20], [8.6, s * 20], [8.6, s * 24.2], [7.6, s * 24.8], [-7.6, s * 24.8], [-8.6, s * 24.2]], ZB, 9.2));
return [
  { name: "base", shape: base, color: "#27407a" },
  { name: "top", shape: top, color: "#e4e6ea" },
  { name: "cladding", shape: clad, color: "#1c2a4d" },
  { name: "bumper-front", shape: bumperFront, color: "#1c2a4d" },
  { name: "bumper-rear", shape: bumperRear, color: "#1c2a4d" },
  { name: "sensors", shape: sensors, color: "#1c2a4d" },
  { name: "steps", shape: steps, color: "#1c2a4d" },
];
