// Dart: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py dart` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 3.6, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 5, { min: 3, max: 10, step: 0.2, unit: "mm" });
const bumperH = Param.number("Bumper height", 8.2, { min: 4, max: 14, step: 0.2, unit: "mm" });
const bumperLift = Param.number("Bumper lift", 3.4, { min: 0, max: 8, step: 0.2, unit: "mm" });
const chinVents = Param.bool("Chin vents", true);

// @kit

const ZB = 5.4;
const side = [[-48, 5.4], [48, 5.4], [48, 14], [45, 22], [40, 26.6], [14, 27.8], [-36, 28.4], [-48, 27]];
const plan = [[-48, 19], [-45, 22], [42, 22], [46, 20], [48, 16]];
const front = [[22, 5.4], [22, 26.6], [20.8, 27.6], [15, 28.4]];
const base = lowerBody(side, plan, front, ZB);
const top = threeView([[10, 27], [0, 36.4], [-16, 36.4], [-41, 26.5]], [[-41, 16], [-16, 18.4], [11, 18.4]], [[18.4, 26], [15, 36.4]]);
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const band = cladding(side, plan, front, ZB, cladH);
const clad = chinVents ? vents(band, side, ZB, [-10.5, -3.5, 3.5, 10.5], 4.4, 2.4) : band;
return [
  { name: "base", shape: base, color: "#c9a24a" },
  { name: "top", shape: top, color: "#1d2024" },
  { name: "cladding", shape: clad, color: "#c9a24a" },
  { name: "bumper-front", shape: bumperFront, color: "#c9c7c1" },
  { name: "bumper-rear", shape: bumperRear, color: "#c9c7c1" },
];
