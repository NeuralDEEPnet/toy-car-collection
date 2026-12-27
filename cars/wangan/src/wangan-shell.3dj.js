// Wangan GT: body shell for 3DJ CAD (https://www.3dj.app). Styling only: wheels, axles and every fit value come from
// shared/garage.py. `python3 scripts/shell_3dj.py wangan` prints this file with the shared kit folded in, ready to build.
// A nineties grand tourer, the smoothest body in the family: one rounded nose, haunches that swell over the rear wheels,
// a cabin drawn as one arc and a hoop wing. The curves are drawn through a few keys and cut into many narrow facets.
const wing = Param.bool("Hoop wing", true);

// @kit

// a smooth curve through the keys [x, v]: a monotone cubic, so it never swings past a key
const curve = (keys) => {
  const n = keys.length, d = keys.slice(1).map((k, i) => (k[1] - keys[i][1]) / (k[0] - keys[i][0]));
  const m = keys.map((_, i) => (i === 0 ? d[0] : i === n - 1 ? d[n - 2] : d[i - 1] * d[i] <= 0 ? 0 : 2 / (1 / d[i - 1] + 1 / d[i])));
  return (x) => {
    let i = 0;
    while (i < n - 2 && x > keys[i + 1][0]) i++;
    const h = keys[i + 1][0] - keys[i][0], t = (x - keys[i][0]) / h, t2 = t * t, t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * keys[i][1] + (t3 - 2 * t2 + t) * h * m[i] + (-2 * t3 + 3 * t2) * keys[i + 1][1] + (t3 - t2) * h * m[i + 1];
  };
};
// a table of keys, one row per x, turned into one curve per column
const curves = (rows) => rows[0].slice(1).map((_, j) => curve(rows.map((r) => [r[0], r[j + 1]])));

// lower body, tail to nose: x, half width, waist z, crest z, crest half width, z of the deck between the crests
const [wd, waist, crest, cw, deck] = curves([
  [-50, 17, 17.6, 22.4, 13, 22.8],
  [-48.6, 19.4, 18, 23.4, 15, 23.8],
  [-46, 20.9, 18.2, 24.2, 16.4, 24.4],
  [-40, 21.7, 18.2, 24.6, 17, 24.6],
  [-34, 22, 18, 25.8, 17.6, 24.9],
  [-28, 22, 17.8, 26.5, 17.8, 25.4],
  [-21, 21.7, 17.4, 25.4, 17.6, 24.6],
  [-12, 21.3, 17, 23.8, 17.2, 23.8],
  [-2, 21.2, 16.6, 23.2, 17, 23.6],
  [8, 21.3, 16.4, 23, 17, 23.5],
  [18, 21.6, 16.3, 22.8, 17, 23],
  [28.5, 21.7, 16.2, 22.3, 16.8, 22],
  [36, 21.3, 15.6, 21.2, 16.2, 21],
  [42, 20, 14.4, 19, 15.2, 19.2],
  [46, 18, 13, 16.4, 13.6, 16.9],
  [48.6, 15, 11.6, 13.8, 11.2, 14.2],
  [50, 11, 10.6, 12, 8, 12.4],
]);
// the underside stays straight, so it never gets a near-flat ledge: it lifts only at the two ends
const sill = (x) => (x < -47.6 ? 5.4 + (3.2 * (-47.6 - x)) / 2.4 : x > 48.6 ? 5.4 + (1.8 * (x - 48.6)) / 1.4 : 5.4);
// half section from the sill to the middle of the deck: tucked rocker, flank, a rounded shoulder into the crest
const section = (x) => {
  const w = wd(x), zw = waist(x), zc = crest(x), c = cw(x), zd = deck(x), z0 = sill(x), tuck = Math.abs(x) > 47 ? 1.2 : 1.8;
  const round = [22, 42, 62, 78].map((a) => {
    const t = (a * Math.PI) / 180;
    return [c + (w - c) * Math.pow(Math.cos(t), 0.77), zw + (zc - zw) * Math.pow(Math.sin(t), 0.77)];
  });
  return [[w - tuck, z0], [w - 0.45 * tuck, z0 + 1.3], [w, z0 + 3], [w, zw], ...round, [c, zc],
    [0.86 * c, zc + 0.3 * (zd - zc)], [0.68 * c, zc + 0.7 * (zd - zc)], [0.45 * c, zd], [0.16 * c, zd + 0.1]];
};
const lower = [-50, -49.4, -48.6, -47.6, -46, -43.5, -40, -37, -34, -31, -28, -24.5, -21, -16.5, -12, -7, -2, 3, 8, 13,
  18, 23.5, 28.5, 32.5, 36, 39, 42, 44, 46, 47.4, 48.6, 49.4, 50].map((x) => [x, section(x)]);

// cabin, one arc from the tail of the hatch glass to the foot of the screen: x, half width at the foot, belt z,
// crown z, half width of the roof rail
const [foot, belt, crown, rail] = curves([
  [-41, 17.4, 23.8, 24.8, 13.8],
  [-36, 18.2, 24.4, 26.8, 14.6],
  [-30, 18.7, 24.6, 28.7, 15],
  [-23, 19, 24.6, 30.2, 15],
  [-16, 19, 24.4, 31, 14.8],
  [-8, 19, 24.2, 31.2, 14.6],
  [-1, 18.9, 24, 30.6, 14.6],
  [5, 18.6, 23.6, 28.8, 15],
  [10, 18.2, 23.3, 26.4, 15.8],
  [15.5, 17.8, 23, 23.6, 16.6],
]);
const cabin = [-41, -38.5, -36, -33, -30, -26.5, -23, -19.5, -16, -12, -8, -4.5, -1, 2, 5, 7.5, 10, 12.5, 15.5].map((x) => {
  const f = foot(x), b = belt(x), top = crown(x), r = rail(x), h = top - b;
  return [x, [[f, 19], [f, b], [f + 0.45 * (r - f), b + 0.44 * h], [r, b + 0.76 * h], [0.93 * r, b + 0.9 * h],
    [0.76 * r, b + 0.975 * h], [0.48 * r, top], [3, top + 0.05]]];
});
// hoop wing: a smooth arch seen from behind, one block down to the deck so nothing bridges; the opening under the
// blade is a dark recess (see wangan.py)
const hoop = sideSolid([[-39.6, 23.6], [-41, 27.4], [-42.6, 30.2], [-44.4, 31.4], [-47.4, 31.6], [-48.9, 31], [-49.6, 29.6], [-49.6, 23]], -20, 20)
  .intersect(frontSolid(mirrorU([[18.6, 22], [18.3, 27], [17, 29.6], [14.6, 31], [10, 31.6]]), -60, -30));
// details: mirrors, door handles, a chin splitter that follows the round nose, side skirts, a diffuser and one big exhaust
const splitter = plinth([[41.6, -20.7], [44.6, -19.9], [47.4, -17.6], [49.4, -14.4], [51, -10], [51, 10], [49.4, 14.4], [47.4, 17.6], [44.6, 19.9], [41.6, 20.7]], 5.4, 7.8);
const skirts = pair((s) => plinth([[-14.4, s * 18], [15, s * 18], [15, s * 22.4], [13.6, s * 22.9], [-13, s * 22.9], [-14.4, s * 22.4]], 5.4, 8.2));
const diffuser = [-6.6, 0, 6.6].reduce((d, y) => d.add(plinth([[-51.2, y - 1.5], [-44, y - 1.5], [-44, y + 1.5], [-51.2, y + 1.5]], 5.4, 9.4)),
  plinth([[-50.4, -9.6], [-44, -9.6], [-44, 9.6], [-50.4, 9.6]], 5.4, 7.4));
return [
  { name: "base", shape: stations(lower), color: "#d9741f" },
  { name: "cabin", shape: stations(cabin), color: "#d9741f" },
  wing && { name: "wing", shape: hoop, color: "#d9741f" },
  { name: "mirrors", shape: mirrors(10.4, 13, 22.2, 24, 3.4, 4.2), color: "#d9741f" },
  { name: "handles", shape: handles(-4.4, 21.1, 18.6), color: "#d9741f" },
  { name: "splitter", shape: splitter, color: "#1c1d20" },
  { name: "skirts", shape: skirts, color: "#1c1d20" },
  { name: "diffuser", shape: diffuser, color: "#1c1d20" },
  { name: "tips", shape: pipe(12.4, onBed(5.4, 2.8), 2.8, -52, -44), color: "#8b8f96" },
];
