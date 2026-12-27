// Chomper: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py chomper` prints this file with the shared kit folded in, ready to build.
// A dinosaur monster truck: a jaw full of blunt teeth, two big eyes and a row of back plates.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.4, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });

// @kit

const ZB = 11.8;
const side = [[-52, ZB], [52, ZB], [56, 20], [56, 41], [48, 47], [22, 48], [-36, 48], [-52, 42]];
const plan = [[-52, 17], [-46, 23], [46, 23], [56, 17]];
const front = [[23, ZB], [23, 40], [18, 49]];
const base = lowerBody(side, plan, front, ZB);
const hump = threeView([[24, 46], [14, 58], [-18, 58], [-34, 46]], [[-35, 18], [25, 18]], [[19, 46], [13.6, 58]]);
const eyes = pair((s) => planBrick([[34, s * 8], [38, s * 5], [44, s * 6], [46, s * 11], [42, s * 16], [36, s * 15]], 46, 55, 2.4));
const plate = (x, z, h) => sideBrick([[x - 5, z - 2], [x + 5, z - 2], [x + 1.6, z + h], [x - 2.4, z + h]], -3, 3, 1.2);
const plates = plate(-24, 54, 9).add(plate(-37, 47, 10), plate(-48, 43, 9));
const jaw = plinth([[46, -21], [57, -17], [61, -10], [61, 10], [57, 17], [46, 21]], ZB, 20, 2);
return [
  { name: "base", shape: base, color: "#4f9a3c" },
  { name: "hump", shape: hump, color: "#4f9a3c" },
  { name: "eyes", shape: eyes, color: "#4f9a3c" },
  { name: "plates", shape: plates, color: "#f2a22c" },
  { name: "jaw", shape: jaw, color: "#4f9a3c" },
];
