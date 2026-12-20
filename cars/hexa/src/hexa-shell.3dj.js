// Hexa: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py hexa` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4.6, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 3, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3.4, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3.4, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 7.6, { min: 3, max: 10, step: 0.2, unit: "mm" });
const bumperH = Param.number("Bumper height", 11, { min: 4, max: 14, step: 0.2, unit: "mm" });
const bumperLift = Param.number("Bumper lift", 6, { min: 0, max: 8, step: 0.2, unit: "mm" });
const chinVents = Param.bool("Chin vents", true);

// @kit

const ZB = 8.4;
const side = [[-47, 8.4], [47, 8.4], [48, 22], [44.5, 32.5], [30, 35.2], [13, 36], [-40, 36], [-48, 32.5], [-48, 18]];
const plan = [[-48, 20], [-44.5, 24], [43.5, 24], [46, 21.5], [48, 16]];
const front = [[24, 8.4], [24, 33.6], [21.6, 36]];
const base = lowerBody(side, plan, front, ZB);
const top = threeView([[14, 34], [5, 46], [-24, 46], [-33, 34]], [[-34, 19], [-24, 20.5], [6, 20.5], [15, 18]], [[20.5, 33], [16, 46]]);
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const band = cladding(side, plan, front, ZB, cladH);
const clad = chinVents ? vents(band, side, ZB, [-9, 0, 9], 6, 3.4) : band;
return [
  { name: "base", shape: base, color: "#dedad1" },
  { name: "top", shape: top, color: "#474a50" },
  { name: "cladding", shape: clad, color: "#8d939c" },
  { name: "bumper-front", shape: bumperFront, color: "#8d939c" },
  { name: "bumper-rear", shape: bumperRear, color: "#8d939c" },
];
