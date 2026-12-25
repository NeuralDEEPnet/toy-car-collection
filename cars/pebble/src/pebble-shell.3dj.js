// Pebble: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py pebble` prints this file with the shared kit folded in, ready to build.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 4, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.6, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 3, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const cladH = Param.number("Cladding height", 6, { min: 3, max: 10, step: 0.2, unit: "mm" });
const bumperH = Param.number("Bumper height", 10, { min: 4, max: 14, step: 0.2, unit: "mm" });
const bumperLift = Param.number("Bumper lift", 4.4, { min: 0, max: 8, step: 0.2, unit: "mm" });

// @kit

// A cyberpunk microbus: a one-box van with a flat face for the light bar, a visor windscreen that runs into one dark
// glass band, armoured lower panels and an equipment pod on the roof (the pod carries the add-on socket).
const ZB = 5.4;
const side = [[-46, 5.4], [46, 5.4], [46, 26], [44.6, 30], [36.5, 44.6], [31, 47.5], [-40, 47.5], [-45, 43.5], [-46, 34]];
const plan = [[-46, 19.5], [-43, 22], [42, 22], [44.8, 19.8], [46, 16]];
const front = [[22, 5.4], [22, 30], [19.6, 44], [15.6, 47.5]];
const base = lowerBody(side, plan, front, ZB);
const pad = (x0, x1, w) => [[x0, -w], [x1, -w], [x1, w], [x0, w]];
const pod = loft([polygon(pad(-30, 2, 10.6)), polygon(pad(-27.6, -0.4, 8.4))], [47.3, 51.3]);
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bumperH, bumperLift);
const clad = cladding(side, plan, front, ZB, cladH);
// details: camera mirrors, door handles, rails beside the pod, overriders on both bumpers and a step under the doors
const rails = pair((s) => block(-37, 29, s * 11.8, s * 14.8, 46.6, 50));
const riders = (x0, x1, h) => pair((s) => block(x0, x1, s * 10.4, s * 14.2, ZB, ZB + h));
const steps = pair((s) => plinth([[-12, s * 19], [12, s * 19], [12, s * 23.6], [11, s * 24.1], [-11, s * 24.1], [-12, s * 23.6]], ZB, 9.2));
return [
  { name: "base", shape: base, color: "#1f4b52" },
  { name: "pod", shape: pod, color: "#12262a" },
  { name: "cladding", shape: clad, color: "#12262a" },
  { name: "bumper-front", shape: bumperFront, color: "#12262a" },
  { name: "bumper-rear", shape: bumperRear, color: "#12262a" },
  { name: "mirrors", shape: mirrors(40.6, 16, 24, 28.8, 5.4, 4.2), color: "#12262a" },
  { name: "handles", shape: handles(8.0, 22, 25.6), color: "#12262a" },
  { name: "rails", shape: rails, color: "#12262a" },
  { name: "overriders", shape: riders(42, 50, 13.4).add(riders(-49.4, -42, 9.4)), color: "#12262a" },
  { name: "steps", shape: steps, color: "#12262a" },
];
