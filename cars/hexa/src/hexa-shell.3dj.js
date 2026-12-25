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

// A cyberpunk rover: a tall six-sided cabin, a hexagonal armour plate on each door, heavy cladding and a light pod
// on the roof (the pod carries the add-on socket).
const ZB = 8.4;
const side = [[-47, 8.4], [47, 8.4], [48, 22], [44.5, 32.5], [30, 35.2], [13, 36], [-40, 36], [-48, 32.5], [-48, 18]];
const plan = [[-48, 20], [-44.5, 24], [43.5, 24], [46, 21.5], [48, 16]];
const front = [[24, 8.4], [24, 33.6], [21.6, 36]];
const base = lowerBody(side, plan, front, ZB);
const top = threeView([[14, 34], [5, 46], [-24, 46], [-33, 34]], [[-34, 19], [-24, 20.5], [6, 20.5], [15, 18]], [[20.5, 33], [16, 46]]);
const pad = (x0, x1, w) => [[x0, -w], [x1, -w], [x1, w], [x0, w]];
const pod = loft([polygon(pad(-22, 0, 11.4)), polygon(pad(-20, -2, 9.2))], [45.6, 48.6]);
// door armour: a hexagon standing on a point, so its underside leans and prints without supports
const HEX = [[0, 33.2], [-6.3, 29.6], [-6.3, 22.4], [0, 18.8], [6.3, 22.4], [6.3, 29.6]];
const plates = sideSolid(HEX, 22, 25.1).add(sideSolid(HEX, -25.1, -22));
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const band = cladding(side, plan, front, ZB, cladH);
const clad = chinVents ? vents(band, side, ZB, [-9, 0, 9], 6, 3.4) : band;
// details: camera mirrors, a bull bar on the bumper, bonnet armour, roof rails beside the pod, a snorkel up the right
// screen pillar, a spare wheel on a carrier that stands on the bed, and steps under the doors
const bull = pair((s) => block(42, 51.4, s * 8.6, s * 12.4, ZB, 24.6)).add(block(42, 50.8, -9, 9, ZB, 21.4));
const armour = sideBrick([[15.4, 34], [15.4, 38], [29.6, 37.4], [41.6, 34.8], [43.4, 31]], -11.4, 11.4).intersect(planSolid([[14, -11.4], [36, -11.4], [44, -6.4], [44, 6.4], [36, 11.4], [14, 11.4]], 30, 40));
const rails = pair((s) => block(-23.6, 3.6, s * 12.4, s * 15.4, 45, 48.4));
const snorkel = sideBrick([[16.4, 33], [12.2, 33], [2.4, 45.6], [2.4, 48.6], [9, 48.6], [9.4, 45.4]], -20.8, -16.8);
const carrier = block(-51, -44, -6.4, 6.4, ZB, 23);
const spare = frontBrick(Array.from({ length: 14 }, (_, i) => [8.8 * Math.cos((i * Math.PI) / 7), 28 + 8.8 * Math.sin((i * Math.PI) / 7)]), -52.2, -44, 1.2);
const steps = pair((s) => plinth([[-9.6, s * 21], [9.6, s * 21], [9.6, s * 25.2], [8.4, s * 25.8], [-8.4, s * 25.8], [-9.6, s * 25.2]], ZB, 12.4));
return [
  { name: "base", shape: base, color: "#d9d6cc" },
  { name: "top", shape: top, color: "#3b3e45" },
  { name: "pod", shape: pod, color: "#3b3e45" },
  { name: "plates", shape: plates, color: "#3b3e45" },
  { name: "cladding", shape: clad, color: "#3b3e45" },
  { name: "bumper-front", shape: bumperFront, color: "#3b3e45" },
  { name: "bumper-rear", shape: bumperRear, color: "#3b3e45" },
  { name: "mirrors", shape: mirrors(9.6, 17, 25.8, 36.8, 5, 4.8), color: "#3b3e45" },
  { name: "bull", shape: bull, color: "#3b3e45" },
  { name: "armour", shape: armour, color: "#d9d6cc" },
  { name: "rails", shape: rails, color: "#3b3e45" },
  { name: "snorkel", shape: snorkel, color: "#3b3e45" },
  { name: "spare", shape: carrier.add(spare), color: "#3b3e45" },
  { name: "steps", shape: steps, color: "#3b3e45" },
];
