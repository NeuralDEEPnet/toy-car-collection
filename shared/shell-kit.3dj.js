// ---- Pocket Garage shell kit (shared/shell-kit.3dj.js): the same lines in every car shell ----
// x = length (front is +x), y = width, z = up, millimetres. A body is three flat views crossed with each other,
// the way the cars were always drawn: side view (x, z), plan view (x, half-width) and section (half-width, z).
const sideSolid = (pts, y0, y1) => polygon(pts).extrude(y1 - y0).rotateX(90).translateY(y1);
const frontSolid = (pts, x0, x1) => polygon(pts).extrude(x1 - x0).rotate([1, 1, 1], 120).translateX(x0);
const planSolid = (pts, z0, z1) => polygon(pts).extrude(z1 - z0).translateZ(z0);
const mirrorY = (pts) => pts.concat(pts.slice().reverse().map(([x, y]) => [x, -y]));
const mirrorU = (pts) => pts.concat(pts.slice().reverse().map(([y, z]) => [-y, z]));
const threeView = (side, plan, front) =>
  sideSolid(side, -30, 30).intersect(planSolid(mirrorY(plan), -5, 120), frontSolid(mirrorU(front), -60, 60));

// -- outlines (plain convex polygons, counter-clockwise) --
const ccw = (pts) => {
  let a = 0;
  pts.forEach(([x, y], i) => { const [u, v] = pts[(i + 1) % pts.length]; a += x * v - u * y; });
  return a > 0 ? pts : pts.slice().reverse();
};
const clip = (pts, a, b, c) => {                      // keep the side where a*x + b*y <= c
  const out = [];
  pts.forEach((p, i) => {
    const q = pts[(i + 1) % pts.length], dp = a * p[0] + b * p[1] - c, dq = a * q[0] + b * q[1] - c;
    if (dp <= 1e-9) out.push(p);
    if ((dp < -1e-9 && dq > 1e-9) || (dp > 1e-9 && dq < -1e-9)) {
      const t = dp / (dp - dq);
      out.push([p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]);
    }
  });
  return out;
};
const tidy = (pts) => pts.filter((p, i) => {          // drop doubled and in-line points
  const a = pts[(i + pts.length - 1) % pts.length], b = pts[(i + 1) % pts.length];
  return Math.abs((p[0] - a[0]) * (b[1] - p[1]) - (p[1] - a[1]) * (b[0] - p[0])) > 1e-6;
});
const spanAt = (pts, v) => {                          // where a view crosses the height v: [least, most]
  const hits = [];
  pts.forEach((p, i) => {
    const q = pts[(i + 1) % pts.length];
    if (p[1] !== q[1] && (p[1] - v) * (q[1] - v) <= 0) hits.push(p[0] + ((q[0] - p[0]) * (v - p[1])) / (q[1] - p[1]));
  });
  return [Math.min(...hits), Math.max(...hits)];
};
// the body's plan outline at height z: the plan view cut to the side view's length and the section's width there
const outlineAt = (side, plan, front, z) => {
  const [x0, x1] = spanAt(side, z), hw = spanAt(mirrorU(front), z)[1];
  let o = ccw(mirrorY(plan));
  o = clip(o, 1, 0, x1); o = clip(o, -1, 0, -x0); o = clip(o, 0, 1, hw); o = clip(o, 0, -1, hw);
  return tidy(o);
};
// move every edge inward by its own distance (negative = outward); corners stay mitred, the point count stays
const inset = (pts, dist) => {
  const n = pts.length;
  const lines = pts.map(([ax, ay], i) => {
    const [bx, by] = pts[(i + 1) % n], len = Math.hypot(bx - ax, by - ay), nx = (by - ay) / len, ny = -(bx - ax) / len;
    return [nx, ny, nx * ax + ny * ay - dist(nx, ny)];
  });
  const out = lines.map((l, i) => {
    const m = lines[(i + n - 1) % n], det = m[0] * l[1] - m[1] * l[0];
    return [(m[2] * l[1] - m[1] * l[2]) / det, (m[0] * l[2] - m[2] * l[0]) / det];
  });
  out.forEach((p, i) => {                             // an edge that turned round means the inset is too deep
    const q = out[(i + 1) % n], a = pts[i], b = pts[(i + 1) % n];
    if ((q[0] - p[0]) * (b[0] - a[0]) + (q[1] - p[1]) * (b[1] - a[1]) <= 0) throw new Error("Undercut is deeper than a body corner allows");
  });
  return out;
};

// -- the undercut: below the sill line every face leans in, like a rocker panel and a raked valance --
// Flanks lean in by `tuck`, the nose by `noseT`, the tail by `tailT`; corner facets blend between them.
// Keep each lean steeper than 45 degrees (sill height greater than the inset) so the body prints without supports.
const lean = (nx, ny) => tuck * ny * ny + (nx > 0 ? noseT : tailT) * nx * nx;
const tub = (outline, z0) =>
  loft([polygon(inset(outline, lean)), polygon(outline)], [z0, z0 + sillH]).add(box(400, 400, 200).translateZ(z0 + sillH));
const lowerBody = (side, plan, front, zb) => {
  const body = threeView(side, plan, front);
  return undercut ? body.intersect(tub(outlineAt(side, plan, front, zb + sillH), zb)) : body;
};

// -- lower cladding: one band right round the car, the way rocker panels, a chin and a rear valance frame a real one.
// It stands CLAD_OUT proud (a touch more than the arch flares, which grow out of it), takes the same undercut as the body,
// and its top slopes back to the body over CLAD_TOP so there is no ledge to catch. `height` is where it meets the body.
const CLAD_OUT = 1.4, CLAD_TOP = 1.6;
const cladding = (side, plan, front, zb, height) => {
  const body = outlineAt(side, plan, front, zb + sillH), ring = inset(body, () => -CLAD_OUT), zt = zb + height;
  const band = planSolid(ring, zb, zt - CLAD_TOP).add(loft([polygon(ring), polygon(body)], [zt - CLAD_TOP, zt]));
  return undercut ? band.intersect(tub(ring, zb)) : band;
};

// -- chin vents: notches through the cladding under the nose, open to the print bed, so the chin reads as an air dam
// (or as the ribs of a skid plate on a truck). `ys` are their centres across the car, `w` the width at the bed and `h`
// the height. Each narrows to VENT_TOP at its roof; keep (w - VENT_TOP) / 2 under 0.8 h so the sides lean steeper than
// 50 degrees and print without supports, and leave at least 2.4 mm of chin between two vents.
const VENT_TOP = 1.8;
const vents = (clad, side, zb, ys, w, h) => {
  const x1 = spanAt(side, zb + sillH)[1], a = w / 2, b = VENT_TOP / 2;
  const slot = (y) => frontSolid([[y - a, zb - 1], [y + a, zb - 1], [y + a, zb], [y + b, zb + h], [y - b, zb + h], [y - a, zb]], x1 - 8, x1 + 4);
  return ys.reduce((c, y) => c.subtract(slot(y)), clad);
};

// -- bumpers: a bar round each end, BUMPER_OUT proud of the body, wrapping BUMPER_WRAP along the flanks, top edge chamfered.
// With no `lift` it stands on the print bed and takes the body's undercut. With a `lift` (at least the sill height) it
// floats above the chin: its underside leans out from the body over BUMPER_UNDER, steeper than 45 degrees, so it still
// prints without supports.
const BUMPER_OUT = 1.7, BUMPER_WRAP = 4.5, BUMPER_EDGE = 0.8, BUMPER_UNDER = 2.6;
const bumpers = (side, plan, front, zb, height, lift = 0) => {
  const body = outlineAt(side, plan, front, zb + sillH), ring = inset(body, () => -BUMPER_OUT);
  const xs = body.map((p) => p[0]), x0 = Math.min(...xs), x1 = Math.max(...xs), z0 = zb + lift, z1 = z0 + BUMPER_UNDER;
  let bar = chamfer(planSolid(ring, lift > 0 ? z1 : zb, zb + height), BUMPER_EDGE, { atZ: zb + height });
  if (lift > 0) bar = bar.add(loft([polygon(inset(body, () => 0.3)), polygon(ring)], [z0, z1]));
  else if (undercut) bar = bar.intersect(tub(ring, zb));
  const end = (cx) => bar.intersect(box(BUMPER_WRAP + 5, 200, 100).translate(cx, 0, zb - 10));
  return [end(x1 - BUMPER_WRAP + (BUMPER_WRAP + 5) / 2), end(x0 + BUMPER_WRAP - (BUMPER_WRAP + 5) / 2)];
};
// -- station bodies: cross-sections along the car, joined by flat facets, for a body that three flat views cannot make
// (a roof that is one arc, wings that stand above a bonnet). A station is [x, half]: `half` is the right half of the
// section, [[half-width, z], ...] from the sill up to the crown. Every station of one body has the same point count,
// stations run from the tail to the nose, and no point sits on the centre line.
const stations = (st) => loft(st.map((s) => polygon(mirrorU(s[1]))), st.map((s) => s[0])).rotate([1, 1, 1], 120);
// -- small details: chunky one-piece shapes for mirrors, handles, lips, skirts and exhausts. Every edge is broken by EDGE,
// nothing that stands clear of the body is thinner than 2.2 (1.6 mm printed), and an underside leans at least 50 degrees or stands on something, so
// they print with the body and leave nothing to snap off.
const EDGE = 0.8;
const brick = (pts, h, c = EDGE) => {                 // a convex outline, extruded with every edge chamfered by c
  const o = tidy(ccw(pts)), i = inset(o, () => c);
  return loft([polygon(i), polygon(o), polygon(o), polygon(i)], [0, c, h - c, h]);
};
const sideBrick = (pts, y0, y1, c) => brick(pts, y1 - y0, c).rotateX(90).translateY(y1);                       // outline (x, z)
const frontBrick = (pts, x0, x1, c) => brick(pts, x1 - x0, c).rotate([1, 1, 1], 120).translateX(x0);           // outline (y, z)
const planBrick = (pts, z0, z1, c) => brick(pts, z1 - z0, c).translateZ(z0);                                   // outline (x, y)
const block = (x0, x1, y0, y1, z0, z1, c) => planBrick([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], z0, z1, c);
const pair = (make) => make(1).add(make(-1));         // the same detail left and right: make(1) and make(-1)
const across = (s, pts) => pts.map(([y, z]) => [s * y, z]);                                                    // front outline on side s
// door mirrors: a block from `yi` (inside the cabin) out to `yo`, its underside leaning back into the shoulder
const MIRROR_LEAN = 1.25;
const mirrors = (x, yi, yo, z, h = 4.2, len = 4.8) => pair((s) =>
  frontBrick(across(s, [[yi, z - MIRROR_LEAN * (yo - yi)], [yo, z], [yo, z + h], [yi, z + h]]), x - len / 2, x + len / 2));
// door handles: a bar on the flank at half-width `y`, 0.9 proud
const handles = (x, y, z, len = 5.4, h = 2) => pair((s) =>
  frontBrick(across(s, [[y - 3, z - 3.9 * MIRROR_LEAN], [y + 0.9, z], [y + 0.9, z + h], [y - 3, z + h]]), x - len / 2, x + len / 2, 0.4));
// a plinth: any convex plan outline standing on the bed (or on a deck), its top edge chamfered: skirts, steps, boxes
const plinth = (pts, z0, z1, c = EDGE) => {
  const o = tidy(ccw(pts));
  return planSolid(o, z0, z1 - c).add(loft([polygon(o), polygon(inset(o, () => c))], [z1 - c, z1]));
};
// a lip or splitter: the outline of the body at its sill line, grown by `out` and lying on the bed. Cut it to one end.
const lipRing = (outline, z0, h, out) => plinth(inset(outline, () => -out), z0, z0 + h);
// exhaust tips: six-sided pipes lying on the bed or standing out of the tail, a flat below and steep sides
const HEXA = [[1, 0], [0.5, 0.87], [-0.5, 0.87], [-1, 0], [-0.5, -0.87], [0.5, -0.87]];
const onBed = (z0, r) => z0 + 0.87 * r;                // the height of a pipe's centre when it lies on the bed
const pipe = (y, z, r, x0, x1) => frontBrick(HEXA.map(([a, b]) => [y + a * r, z + b * r]), x0, x1, 0.5);
// ---- end of the shell kit ----
