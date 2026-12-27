// Touge: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py touge` prints this file with the shared kit folded in, ready to build.
// An eighties rear-drive hatch coupe: a long flat bonnet, a low glasshouse with a fast hatch, pop-up lamps standing on
// the nose, and a dark lower half that ends on one line right round the car, bumpers included.
const undercut = Param.bool("Undercut", true);
const sillH = Param.number("Sill height", 3, { min: 1, max: 6, step: 0.2, unit: "mm" });
const tuck = Param.number("Rocker tuck", 2.2, { min: 0.4, max: 4, step: 0.2, unit: "mm" });
const noseT = Param.number("Nose undercut", 2.6, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const tailT = Param.number("Tail undercut", 2.6, { min: 0.4, max: 5, step: 0.2, unit: "mm" });
const bandH = Param.number("Dark lower half height", 9.2, { min: 6, max: 12, step: 0.2, unit: "mm" });
const lampsUp = Param.bool("Pop-up lamps raised", true);

// @kit

const ZB = 5.4;
const side = [[-49, 5.4], [49, 5.4], [49, 18.2], [47.4, 19.8], [18, 23.6], [-41.5, 24.6], [-46.4, 25.6], [-48.4, 25.2], [-49, 23.6]];
const plan = [[-49, 19.4], [-47, 22], [44, 22], [47.4, 20.6], [49, 17.4]];
const front = [[22, 5.4], [22, 16], [21.2, 22.6], [19.4, 25.6]];
const base = lowerBody(side, plan, front, ZB);
// glasshouse: a raked screen, a flat roof and one fast plane for the hatch, sides leaning in
const cabin = threeView(
  [[19.6, 22.4], [6.4, 33.2], [4.4, 34.2], [-17.6, 34.2], [-19.8, 33.4], [-42.6, 24.4], [-42.6, 22.4]],
  [[-43, 18.4], [-20, 19.6], [8, 19.6], [20, 18.6]],
  [[19.8, 22], [16.2, 32.8], [14.6, 34.2]]
);
// pop-up lamps: a wedge on each front corner of the bonnet, lid sloping back to the bonnet, lens on the upright face
const pod = (y0, y1) =>
  sideSolid([[45.8, 19], [45.8, 24.6], [45, 25.4], [42, 25.4], [32.5, 21], [32.5, 19]], y0, y1).intersect(
    frontSolid([[y0, 18], [y1, 18], [y1 - 0.8, 25.4], [y0 + 0.8, 25.4]], 30, 50));
const band = cladding(side, plan, front, ZB, bandH);
// bumpers end on the same line as the dark lower half, so one filament change prints the two-tone
const [bumperFront, bumperRear] = bumpers(side, plan, front, ZB, bandH);
// details: door mirrors and handles, a ducktail on the hatch, a chin lip, twin exhaust tips and blank number plates
const sill = outlineAt(side, plan, front, ZB + sillH);
const lip = lipRing(sill, ZB, 2.4, 2.4).intersect(box(20, 60, 40).translate(51.4, 0, 0));
const spoiler = sideBrick([[-39, 25.4], [-45, 28.2], [-49.4, 28.2], [-49.4, 23], [-39, 23]], -17.4, 17.4);
const tips = pipe(-10.4, onBed(ZB, 2), 2, -52, -44).add(pipe(-14.8, onBed(ZB, 2), 2, -52, -44));
const plates = block(49.4, 51.5, -4.8, 4.8, 8.4, 12.4, 0.4).add(block(-49.8, -47, -4.4, 4.4, 17.3, 21.3, 0.4));
return [
  { name: "base", shape: base, color: "#f1efe9" },
  { name: "cabin", shape: cabin, color: "#f1efe9" },
  lampsUp && { name: "pods", shape: pod(8.8, 19.6).add(pod(-19.6, -8.8)), color: "#f1efe9" },
  { name: "band", shape: band, color: "#1c1d20" },
  { name: "bumper-front", shape: bumperFront, color: "#1c1d20" },
  { name: "bumper-rear", shape: bumperRear, color: "#1c1d20" },
  { name: "mirrors", shape: mirrors(12.6, 15, 22.6, 26, 3.6, 4.4), color: "#1c1d20" },
  { name: "handles", shape: handles(-3.6, 21.3, 20.8), color: "#1c1d20" },
  { name: "spoiler", shape: spoiler, color: "#f1efe9" },
  { name: "lip", shape: lip, color: "#1c1d20" },
  { name: "tips", shape: tips, color: "#8b8f96" },
  { name: "plates", shape: plates, color: "#f1efe9" },
];
