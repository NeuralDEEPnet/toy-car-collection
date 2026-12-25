// Wangan GT: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py wangan` prints this file with the shared kit folded in, ready to build.
// A nineties grand tourer: a long rounded nose, a bubble cabin set well back, a short deck and a tall hoop wing.
const wing = Param.bool("Hoop wing", true);

// @kit

// lower body, tail to nose. Each half section: sill, flank, waist, shoulder, crest, then three points across the deck
const lower = [
  [-50, [[15.8, 8.6], [17, 10], [17, 18.2], [16.4, 21], [14, 22.6], [10, 23.2], [6, 23.4], [3, 23.4]]],
  [-47.6, [[18.4, 5.4], [20.4, 8], [20.4, 18.4], [19.6, 21.6], [16.6, 23.6], [12, 24], [6, 24.2], [3, 24.2]]],
  [-40, [[19.8, 5.4], [21.8, 8], [21.8, 18], [21, 22.6], [17.6, 24.4], [13, 24.5], [6, 24.6], [3, 24.6]]],
  [-34, [[19.9, 5.4], [21.9, 8], [21.9, 17.8], [21.1, 24.4], [17.7, 25.4], [13, 25.2], [6, 25], [3, 25]]],
  [-28, [[20, 5.4], [22, 8], [22, 17.6], [21.2, 25.8], [17.8, 26.4], [13, 26], [6, 25.6], [3, 25.6]]],
  [-22, [[19.9, 5.4], [21.9, 8], [21.9, 17.4], [21.1, 24.4], [17.8, 25.4], [13, 25], [6, 24.8], [3, 24.8]]],
  [-14, [[19.8, 5.4], [21.8, 8], [21.8, 17], [21, 22.4], [17.8, 24.1], [13, 24.1], [6, 24], [3, 24]]],
  [4, [[19.6, 5.4], [21.6, 8], [21.6, 16.6], [20.8, 21.2], [17.6, 23.4], [13, 23.4], [6, 23.4], [3, 23.4]]],
  [15, [[19.6, 5.4], [21.6, 8], [21.6, 16.4], [20.8, 20.9], [17.4, 22.8], [13, 22.9], [6, 23], [3, 23]]],
  [28.5, [[19.6, 5.4], [21.6, 8], [21.6, 16], [20.8, 21], [17, 22], [12, 21.7], [6, 21.6], [3, 21.6]]],
  [38, [[19, 5.4], [21, 8], [21, 15.4], [20.2, 19.6], [16.4, 20.8], [12, 20.5], [6, 20.4], [3, 20.4]]],
  [45, [[17, 5.4], [19, 8], [19, 13.6], [18.2, 15.8], [15, 17], [11, 17], [6, 17.2], [3, 17.2]]],
  [48.6, [[13.6, 5.4], [15.6, 8], [15.6, 11.6], [15, 12.8], [12.6, 13.6], [9, 13.8], [5, 14], [2.5, 14]]],
  [50, [[10.8, 7.2], [12, 8.6], [12, 10.6], [11.6, 11.4], [10, 12], [7, 12.2], [4, 12.2], [2, 12.2]]],
];
// bubble cabin: a fast screen, a short roof and a long hatch glass. Half section: foot, belt, roof rail, roof edge, crown
const cabin = [
  [-41, [[17.6, 19], [17.6, 24], [15.6, 24.3], [12.6, 24.6], [4, 24.8]]],
  [-36, [[18.2, 19], [18.2, 24.6], [15.6, 25.6], [12.6, 26.2], [4, 26.5]]],
  [-26, [[18.8, 19], [18.8, 24.6], [15.4, 28], [12.6, 29], [4, 29.5]]],
  [-16, [[19, 19], [19, 24.4], [15, 29.6], [12.4, 30.6], [4, 31]]],
  [-8, [[19, 19], [19, 24.2], [14.8, 29.8], [12.2, 30.8], [4, 31.2]]],
  [0, [[18.8, 19], [18.8, 24], [15, 29], [12.4, 30], [4, 30.4]]],
  [15.5, [[17.8, 19], [17.8, 23], [17.4, 23.2], [15, 23.4], [4, 23.6]]],
];
// hoop wing as one block, so nothing bridges: the opening under the blade is a dark recess (see wangan.py)
const hoop = sideSolid([[-39.6, 23.6], [-42.8, 31.6], [-48.6, 31.6], [-49.6, 30.4], [-49.6, 23]], -18, 18)
  .intersect(frontSolid(mirrorU([[18, 22], [16.4, 31.6]]), -60, -30));
// details: mirrors, door handles, a chin splitter, side skirts, a rear diffuser and one big exhaust
const splitter = plinth([[41.6, -20.4], [44.6, -19.6], [48.4, -15.8], [51, -11], [51, 11], [48.4, 15.8], [44.6, 19.6], [41.6, 20.4]], 5.4, 7.8);
const skirts = pair((s) => plinth([[-14.4, s * 18], [15, s * 18], [15, s * 22.4], [13.6, s * 22.9], [-13, s * 22.9], [-14.4, s * 22.4]], 5.4, 8.2));
const diffuser = [-6.6, 0, 6.6].reduce((d, y) => d.add(plinth([[-51.2, y - 1.5], [-44, y - 1.5], [-44, y + 1.5], [-51.2, y + 1.5]], 5.4, 9.4)),
  plinth([[-50.4, -9.6], [-44, -9.6], [-44, 9.6], [-50.4, 9.6]], 5.4, 7.4));
return [
  { name: "base", shape: stations(lower), color: "#d9741f" },
  { name: "cabin", shape: stations(cabin), color: "#d9741f" },
  wing && { name: "wing", shape: hoop, color: "#d9741f" },
  { name: "mirrors", shape: mirrors(10.4, 13, 22.2, 24, 3.4, 4.2), color: "#d9741f" },
  { name: "handles", shape: handles(-4.4, 21.2, 18.6), color: "#d9741f" },
  { name: "splitter", shape: splitter, color: "#1c1d20" },
  { name: "skirts", shape: skirts, color: "#1c1d20" },
  { name: "diffuser", shape: diffuser, color: "#1c1d20" },
  { name: "tips", shape: pipe(12.4, onBed(5.4, 2.8), 2.8, -52, -44), color: "#8b8f96" },
];
