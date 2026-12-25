// Vektor: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py vektor` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 3.4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.8, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 5.4, { min: 3, max: 10, step: 0.2, unit: "mm" });
const chinVents = Param.bool("Chin vents", true);

// @kit

// A cyberpunk endurance racer: a low wide wedge, a narrow fighter canopy down the middle and two thick swept fins
// that grow out of the rear deck.
const ZB = 5.4;
const side = [[-50, 5.4], [50, 5.4], [50, 13.5], [43, 21], [28, 25.6], [7, 30], [-30, 31.5], [-50, 30]];
const plan = [[-50, 20.5], [-44, 23], [42, 23], [47, 19.5], [50, 14]];
const front = [[23, 5.4], [23, 28.8], [21.5, 30.5], [14, 31.5]];
const base = lowerBody(side, plan, front, ZB);
const top = threeView([[22, 25.5], [2, 36.2], [-22, 36.2], [-46, 29.5]], [[-47, 12], [-22, 15.5], [3, 15.5], [23, 11]], [[17, 24], [12.5, 36.2]]);
// fins: wide at the root, over 3 mm thick at the top once printed, leading edge swept back
const quad = (x0, x1, y0, y1) => [[x0, y0], [x1, y0], [x1, y1], [x0, y1]];
const fin = (s) => loft([polygon(quad(-50, -34, s > 0 ? 13.8 : -19.6, s > 0 ? 19.6 : -13.8)), polygon(quad(-49.4, -43.4, s > 0 ? 14.6 : -18.8, s > 0 ? 18.8 : -14.6))], [28.6, 39]);
const band = cladding(side, plan, front, ZB, cladH);
const clad = chinVents ? vents(band, side, ZB, [-7.5, 0, 7.5], 5, 2.4) : band;
// details: camera mirrors, door handles, a second splitter layer, shoulder pods ahead of the rear wheels and one big jet
const sill = outlineAt(side, plan, front, ZB + sillH);
const splitter = lipRing(sill, ZB, 2.4, 2.2).intersect(box(20, 60, 40).translate(54, 0, 0));
const pods = pair((s) => sideBrick([[-0.6, 17], [-13.6, 17], [-13.6, 26.4], [-7.4, 26.4]], s > 0 ? 20 : -24.8, s > 0 ? 24.8 : -20));
const jet = pipe(0, onBed(ZB, 4.6), 4.6, -51.4, -40);
const spine = sideBrick([[-26, 32], [-33, 35.9], [-46.8, 35.9], [-49.4, 33], [-49.4, 28], [-26, 28]], -2.4, 2.4);
return [
  { name: "base", shape: base, color: "#39414f" },
  { name: "top", shape: top, color: "#1c2029" },
  { name: "fins", shape: fin(1).add(fin(-1)), color: "#39414f" },
  { name: "cladding", shape: clad, color: "#1c2029" },
  { name: "mirrors", shape: mirrors(9.4, 14, 24.6, 31, 4.2, 4.8), color: "#39414f" },
  { name: "handles", shape: handles(5.0, 23, 23.4), color: "#1c2029" },
  { name: "splitter", shape: splitter, color: "#1c2029" },
  { name: "pods", shape: pods, color: "#39414f" },
  { name: "jet", shape: jet, color: "#1c2029" },
  { name: "spine", shape: spine, color: "#1c2029" },
];
