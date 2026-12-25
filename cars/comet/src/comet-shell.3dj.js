// Comet: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py comet` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 3.8, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 4.4, { min: 3, max: 10, step: 0.2, unit: "mm" });

// @kit

// A cyberpunk muscle fastback: a chisel nose with a flat face for the light bar, a long bonnet with a ram scoop,
// a slit-window cabin whose rear glass hides under stepped louvres, and a square tail with a kicked-up lip.
const ZB = 5.4;
const side = [[-49, 5.4], [49, 5.4], [49, 19.6], [46.6, 23.4], [40, 26.4], [10, 28], [-32, 28.6], [-46.5, 28.6], [-49, 26.2], [-49, 12]];
const plan = [[-49, 19], [-46, 22], [44, 22], [47.6, 20.4], [49, 17.6]];
const front = [[22, 5.4], [22, 26.2], [20.6, 27.6], [15, 28.6]];
const base = lowerBody(side, plan, front, ZB);
const top = threeView([[11, 27], [1, 37.6], [-18, 37.6], [-44, 28]], [[-45, 16.6], [-18, 18.4], [11, 18.4]], [[18.4, 26], [15, 37.6]]);
// louvres: five steps down the fastback, each with a flat top and an upright back, so nothing overhangs
const fast = (x) => 37.6 - (9.6 / 26) * (-18 - x), PITCH = 4.4;
const louvre = (i) => { const x = -20 - i * PITCH; return sideSolid([[x, fast(x) - 1], [x - PITCH + 0.4, fast(x - PITCH + 0.4) - 1], [x - PITCH + 0.4, fast(x)], [x, fast(x)]], -11.6, 11.6); };
const louvres = [1, 2, 3, 4].reduce((s, i) => s.add(louvre(i)), louvre(0));
const pad = (x0, x1, w) => [[x0, -w], [x1, -w], [x1, w], [x0, w]];
const scoop = loft([polygon(pad(14, 36, 7)), polygon(pad(16.4, 34, 5.2))], [26.4, 29.8]);
const lip = sideSolid([[-41, 28.2], [-49, 31.4], [-49.6, 30.8], [-49.6, 26], [-46, 26]], -19, 19).intersect(frontSolid(mirrorU([[19, 24], [17.6, 31.4]]), -60, -30));
const clad = cladding(side, plan, front, ZB, cladH);
// details: camera-pod mirrors, door handles, side pipes above the cladding, twin thrusters and a layered splitter
const sill = outlineAt(side, plan, front, ZB + sillH);
const splitter = lipRing(sill, ZB, 2.4, 2.8).intersect(box(20, 60, 40).translate(53, 0, 0));
const pipes = pair((s) => brick(HEXA.map(([a, b]) => [s * 22.1 + a * 1.9, 10.2 + b * 1.9]), 26.4, 0.6).rotate([1, 1, 1], 120).translateX(-13.2));
const thrusters = pair((s) => pipe(s * 7.4, onBed(ZB, 3), 3, -51.4, -42));
return [
  { name: "base", shape: base, color: "#4a4f58" },
  { name: "top", shape: top, color: "#1b1d22" },
  { name: "louvres", shape: louvres, color: "#1b1d22" },
  { name: "scoop", shape: scoop, color: "#4a4f58" },
  { name: "lip", shape: lip, color: "#4a4f58" },
  { name: "cladding", shape: clad, color: "#1b1d22" },
  { name: "mirrors", shape: mirrors(6.4, 16, 24, 29.6, 4.6, 5.4), color: "#4a4f58" },
  { name: "handles", shape: handles(1.6, 22, 23), color: "#1b1d22" },
  { name: "pipes", shape: pipes, color: "#1b1d22" },
  { name: "thrusters", shape: thrusters, color: "#1b1d22" },
  { name: "splitter", shape: splitter, color: "#1b1d22" },
];
