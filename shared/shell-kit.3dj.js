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

// -- bumpers: a bar round each end, BUMPER_OUT proud of the body, wrapping BUMPER_WRAP along the flanks.
// It stands on the print bed with the body, its top edge is chamfered, and it takes the same undercut.
const BUMPER_OUT = 1.7, BUMPER_WRAP = 4.5, BUMPER_EDGE = 0.8;
const bumpers = (side, plan, front, zb, height) => {
  const body = outlineAt(side, plan, front, zb + sillH), ring = inset(body, () => -BUMPER_OUT);
  const xs = body.map((p) => p[0]), x0 = Math.min(...xs), x1 = Math.max(...xs);
  let bar = chamfer(planSolid(ring, zb, zb + height), BUMPER_EDGE, { atZ: zb + height });
  if (undercut) bar = bar.intersect(tub(ring, zb));
  const end = (cx) => bar.intersect(box(BUMPER_WRAP + 5, 200, 100).translate(cx, 0, zb - 10));
  return [end(x1 - BUMPER_WRAP + (BUMPER_WRAP + 5) / 2), end(x0 + BUMPER_WRAP - (BUMPER_WRAP + 5) / 2)];
};
// ---- end of the shell kit ----
