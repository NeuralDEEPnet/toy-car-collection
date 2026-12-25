// Boxer 73: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py boxer` prints this file with the shared kit folded in, ready to build.
// A seventies rear-engined coupe: front wings that stand above a falling bonnet and end in the lamps, one roof arc
// from the screen to the tail, rear haunches that rise over the wheels to the base of the glass, and a ducktail.
const ducktail = Param.bool("Ducktail", true);

// @kit

// lower body, tail to nose. Each half section: sill, flank, waist, shoulder, wing crest, valley, deck, deck centre
const lower = [
  [-50.5, [[15.6, 8.6], [16.8, 10], [16.8, 16.8], [16.2, 18], [13.6, 19.2], [10, 19.4], [6, 19.6], [3, 19.6]]],
  [-48.5, [[17.6, 5.4], [19.6, 8], [19.6, 16.8], [19, 18.8], [15.8, 20.4], [12, 20.5], [6, 20.6], [3, 20.6]]],
  [-40, [[19.6, 5.4], [21.6, 8], [21.6, 17.2], [20.8, 21.4], [17.2, 22.8], [13, 22.8], [6, 22.8], [3, 22.8]]],
  [-33, [[19.9, 5.4], [21.9, 8], [21.9, 17.4], [21.1, 23.6], [17.4, 24.6], [13, 24.6], [6, 24.6], [3, 24.6]]],
  [-29, [[19.95, 5.4], [21.95, 8], [21.95, 17.4], [21.2, 25], [17.5, 25.9], [13, 25.9], [6, 25.9], [3, 25.9]]],
  [-25, [[20, 5.4], [22, 8], [22, 17.4], [21.3, 25.8], [17.6, 26.6], [13, 26.6], [6, 26.6], [3, 26.6]]],
  [-21, [[19.7, 5.4], [21.7, 8], [21.7, 17.3], [21.05, 25], [17.55, 25.9], [13, 25.9], [6, 25.9], [3, 25.9]]],
  [-17, [[19.4, 5.4], [21.4, 8], [21.4, 17.2], [20.8, 23.4], [17.5, 24.4], [13, 24.4], [6, 24.4], [3, 24.4]]],
  [4, [[18.6, 5.4], [20.6, 8], [20.6, 16.5], [20, 21.2], [17.5, 23.8], [13, 23.8], [6, 23.8], [3, 23.8]]],
  [17.5, [[18.7, 5.4], [20.7, 8], [20.7, 16], [20.1, 21.2], [17.4, 23.8], [13.4, 23.4], [6, 24], [3, 24.1]]],
  [30, [[18.9, 5.4], [20.9, 8], [20.9, 16], [20.3, 21.4], [16.2, 23], [11.8, 20.6], [7, 21.7], [3, 21.9]]],
  [38, [[18.8, 5.4], [20.8, 8], [20.8, 15.6], [20.1, 20.6], [16, 22.6], [11.6, 19.8], [7, 20.5], [3, 20.7]]],
  [44, [[18.2, 5.4], [20.2, 8], [20.2, 14.6], [19.4, 18.2], [15.4, 21.3], [11, 17.6], [6.5, 17.8], [3, 18]]],
  [47.6, [[17, 5.4], [19, 8], [19, 12.6], [18.4, 13.8], [15, 15.4], [10.4, 14.8], [6, 14.8], [3, 14.8]]],
  [49.5, [[15.4, 7.8], [16.6, 9.2], [16.6, 11.8], [16.2, 12.6], [14, 13.4], [10, 13.6], [6, 13.6], [3, 13.6]]],
];
// cabin and fastback: one arc from the base of the screen to the tail. Half section: foot, belt, roof rail, roof edge, crown
const cabin = [
  [-49.5, [[16.2, 17], [16.2, 20.2], [14.4, 20.6], [11.6, 21], [4, 21.2]]],
  [-44, [[17.2, 18], [17.2, 22], [15.2, 22.7], [12.2, 23.2], [4, 23.5]]],
  [-36, [[18.2, 18], [18.2, 24.2], [15.6, 25.6], [12.6, 26.4], [4, 26.9]]],
  [-26, [[18.9, 18], [18.9, 25.4], [15.8, 28.9], [12.9, 30.3], [4, 30.9]]],
  [-16, [[19.1, 18], [19.1, 25.4], [15.6, 32], [12.8, 33.7], [4, 34.4]]],
  [-6, [[19, 18], [19, 25.2], [15.2, 33.9], [12.6, 35.7], [4, 36.4]]],
  [4, [[18.8, 18], [18.8, 25], [15, 34.2], [12.6, 36], [4, 36.7]]],
  [10.5, [[18.6, 18], [18.6, 24.8], [15.2, 33.2], [12.8, 34.8], [4, 35.5]]],
  [21, [[17.4, 18], [17.4, 23.9], [17.1, 24.1], [15, 24.3], [4, 24.5]]],
];
const tail = sideSolid([[-40, 22.6], [-49.5, 26.4], [-50.5, 25.8], [-50.5, 19.2], [-44, 19.2]], -16.2, 16.2)
  .intersect(frontSolid(mirrorU([[16.2, 18], [14.4, 26.4]]), -60, -30));
// round lamps: a short drum set into the end of each wing, leaning back, so the lens sits on one flat face
const LAMP = [46.2, 14.9, 19.0], LAMP_R = 4.5, LEAN = 52;
const drum = (sy) => cylinder(9, LAMP_R).rotateY(LEAN)
  .translate(LAMP[0] - 9 * Math.sin((LEAN * Math.PI) / 180), sy * LAMP[1], LAMP[2] - 9 * Math.cos((LEAN * Math.PI) / 180));
// details: mirrors and door handles, a chin lip, rubber blocks on both bumpers, a fuel cap on the wing, one exhaust
const lip = plinth([[39.6, -19.6], [44.6, -19.4], [48.4, -17], [50.6, -13], [50.6, 13], [48.4, 17], [44.6, 19.4], [39.6, 19.6]], 5.4, 7.8);
const blocks = pair((s) => block(46, 51, s * 7.6 - 1.4, s * 7.6 + 1.4, 7.6, 13.4, 0.6).add(block(-52, -47, s * 9.6 - 1.4, s * 9.6 + 1.4, 7, 12.8, 0.6)));
const cap = cylinder(2, 2.2).translate(21.6, 14.6, 22.8);
return [
  { name: "base", shape: stations(lower), color: "#f4f2ec" },
  { name: "cabin", shape: stations(cabin), color: "#f4f2ec" },
  { name: "lamps", shape: drum(1).add(drum(-1)), color: "#f4f2ec" },
  ducktail && { name: "ducktail", shape: tail, color: "#f4f2ec" },
  { name: "mirrors", shape: mirrors(12.8, 14, 22, 25.4, 3.6, 4.2), color: "#f4f2ec" },
  { name: "handles", shape: handles(-1.4, 20, 19.8), color: "#1c1d20" },
  { name: "lip", shape: lip, color: "#f4f2ec" },
  { name: "blocks", shape: blocks, color: "#1c1d20" },
  { name: "cap", shape: cap, color: "#1c1d20" },
  { name: "tips", shape: pipe(-12.6, onBed(5.4, 2.3), 2.3, -52.4, -44), color: "#1c1d20" },
];
