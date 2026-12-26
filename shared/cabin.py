#!/usr/bin/env python3
"""See-through versions of a car: an open cabin with a modelled interior and a clear roof that presses on.

A car that offers one has `build(open_top=True)`. That sets `car.cabin`, and Car.build() calls Cabin.apply() before it
cuts the snap-in bearings, so the roof over each clip is checked against the cabin floor like against any other skin.

The body keeps its windscreen, its pillars and its sills. Its roof is cut off flat over the cabin, so the side windows
are open notches with nothing to bridge, and the interior prints standing on the floor. The roof comes back as a
separate flat plate for clear filament, with a tongue at each end that presses into the cabin.

All numbers are printed millimetres. x = front, y = left, z = up.
"""
import math
from garage import CS, M, SOCKET_GAP, SOCKET_RIB, box, m3, mount_socket, poly

WALL = 1.6             # body left round the cabin
PLATE_T = 2.2          # thickness of the clear roof
PLATE_CHAMFER = 0.6    # broken edges on the clear roof
TONGUE_T, TONGUE_D = 1.4, 1.8    # thickness and depth of the two tongues under the roof
TONGUE_GAP = SOCKET_GAP          # the same light press as the add-on socket (untested)
TONGUE_RIB = SOCKET_RIB
LEDGE = 1.6            # how far the roof plate reaches past each end of the cabin
THROAT = 1.0           # the top of the cabin is straight-walled this far down, so the walls end square, not in a lip
HEADROOM = 0.3         # air between the interior and the underside of the roof


def ring(r, n, x=0.0, y=0.0, turn=None):
    turn = math.pi / n if turn is None else turn
    return [(x + r * math.cos(turn + i * 2 * math.pi / n), y + r * math.sin(turn + i * 2 * math.pi / n)) for i in range(n)]


def stack(*levels):
    """Hull through levels of (z, outline). Used for every chamfered or tapered shape here."""
    return M.hull_points([(x, y, z) for z, pts in levels for x, y in pts])


def pill(x0, x1, y0, y1, c=0.6):
    """A rectangle in plan with its corners cut."""
    return [(x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c), (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c)]


def block(x0, x1, y0, y1, z0, z1, c=0.6):
    """A box with chamfered corners and a chamfered top."""
    return stack((z0, pill(x0, x1, y0, y1, c)), (z1 - c, pill(x0, x1, y0, y1, c)), (z1, pill(x0 + c, x1 - c, y0 + c, y1 - c, c / 2)))


# ---------------- interior pieces (all stand on the floor, nothing needs support) ----------------
def seat(x, y, floor, face=1, back=6.0, width=5.6, cushion=1.8):
    """A bucket seat whose occupant looks towards face * x. The backrest leans away by about 14 degrees."""
    f = face
    base = block(*sorted((x - 1.4 * f, x + 3.0 * f)), y - width / 2, y + width / 2, floor - 0.1, floor + cushion)
    lean, top = 0.25 * back, floor + back
    def slab_at(dx, hw):
        return pill(*sorted((x - (1.8 + dx) * f, x - (0.0 + dx) * f)), y - hw, y + hw, 0.5)
    rest = stack((floor - 0.1, slab_at(0, width / 2)), (top - 0.7, slab_at(lean * 0.9, width / 2 - 0.2)), (top, slab_at(lean, width / 2 - 1.1)))
    return base + rest


def bot(x, y, z, face=1, scale=1.0, ears=False):
    """A little robot sitting on a seat at height z: a torso, a faceted head and a visor slot. With ears, a robot dog."""
    s, f = scale, face
    torso = stack((z - 0.3, pill(x - 1.3 * s, x + 1.3 * s, y - 2.0 * s, y + 2.0 * s)),
                  (z + 2.0 * s, pill(x - 1.0 * s, x + 1.0 * s, y - 1.5 * s, y + 1.5 * s)))
    h = z + 1.9 * s
    head = stack((h, ring(1.1 * s, 8, x, y)), (h + 1.0 * s, ring(2.0 * s, 8, x, y)), (h + 2.5 * s, ring(2.0 * s, 8, x, y)), (h + 3.2 * s, ring(1.3 * s, 8, x, y)))
    head -= box(*sorted((x + 1.45 * s * f, x + 3.0 * s * f)), y - 1.4 * s, y + 1.4 * s, h + 1.4 * s, h + 2.3 * s)
    man = torso + head
    if ears:
        for side in (-1, 1):
            man += stack((h + 2.4 * s, ring(0.9 * s, 6, x, y + side * 1.1 * s)), (h + 4.1 * s, ring(0.45 * s, 6, x, y + side * 1.3 * s)))
        man += stack((h + 0.2 * s, pill(x, x + 2.0 * f * s, y - 0.9 * s, y + 0.9 * s, 0.3)) if f > 0 else (h + 0.2 * s, pill(x - 2.0 * s, x, y - 0.9 * s, y + 0.9 * s, 0.3)),
                     (h + 1.1 * s, pill(*sorted((x + 1.4 * f * s, x + 2.7 * f * s)), y - 0.9 * s, y + 0.9 * s, 0.3)))
    return man


def steering_wheel(x, y, floor, z, r=2.4):
    """A wheel on a column, rim up: a disc on a cone, with three spokes left by two grooves."""
    col = stack((floor - 0.1, ring(1.1, 10, x, y)), (z - 1.6, ring(1.1, 10, x, y)))
    disc = stack((z - 1.6, ring(1.1, 16, x, y)), (z - 0.3, ring(r, 16, x, y)), (z + 0.4, ring(r - 0.3, 16, x, y)))
    groove = CS([ring(r - 0.95, 24, x, y)]) - CS([ring(0.7, 12, x, y)])
    for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6):
        groove -= poly([(x + rr * math.cos(a) - w * math.sin(a), y + rr * math.sin(a) + w * math.cos(a)) for rr, w in ((0, -0.45), (r, -0.45), (r, 0.45), (0, 0.45))])
    return col + disc - groove.extrude(2.0).translate([0, 0, z - 0.2])


def dash(x0, x1, half, floor, z):
    """The dashboard: a solid shelf against the front wall with a raised screen and two round dials."""
    man = block(x0, x1, -half, half, floor - 0.1, z, 0.6)
    man += block(x0 + 0.2, x0 + 1.4, -3.0, 3.0, z - 0.1, z + 0.9, 0.3)
    for side in (-1, 1):
        man += stack((z - 0.1, ring(1.1, 10, x0 + 1.2, side * (half - 2.0))), (z + 0.6, ring(0.8, 10, x0 + 1.2, side * (half - 2.0))))
    return man


def table(x, floor, z, r=4.0):
    """A hex table on a fat post with a faceted data crystal on it."""
    post = stack((floor - 0.1, ring(1.6, 6, x)), (z - 2.0, ring(1.6, 6, x)))
    top = stack((z - 2.6, ring(1.6, 6, x)), (z - 0.6, ring(r, 6, x)), (z, ring(r - 0.3, 6, x)))
    gem = stack((z - 0.1, ring(1.2, 6, x)), (z + 1.2, ring(2.1, 6, x)), (z + 2.6, ring(1.2, 6, x)), (z + 3.3, ring(0.5, 6, x)))
    return post + top + gem


def parcel(x, y, floor, sx=5.0, sy=4.0, h=3.0):
    """Cargo: a strapped crate."""
    man = block(x - sx / 2, x + sx / 2, y - sy / 2, y + sy / 2, floor - 0.1, floor + h, 0.5)
    return man - box(x - 0.5, x + 0.5, y - sy, y + sy, floor + h - 0.45, floor + h + 1)


# ---------------- the cut ----------------
class Cabin:
    """plate: (x_rear, x_front, half width) of the clear roof. roof: the height the flat top of the plate sits at.
    floor: cabin floor. windows: side openings as (x, z) outlines; each runs up to the roof plate. ends: (rear, front) of the
    cabin, LEDGE inside the plate. interior: a function of this Cabin returning the solids that stand on the floor."""

    def __init__(s, plate, roof, floor, windows, interior, ends=None):
        s.plate_x0, s.plate_x1, s.plate_half = plate
        s.roof, s.floor, s.windows, s.interior = roof, floor, windows, interior
        s.z_cut = roof - PLATE_T
        s.x0, s.x1 = ends or (s.plate_x0 + LEDGE, s.plate_x1 - LEDGE)

    def apply(s, car, body, inlays):
        """Returns the open body. Sets car.roof_plate (assembled position) and car.inside (the interior solids)."""
        core = body
        for v in ((WALL, 0, 0), (-WALL, 0, 0), (0, WALL, 0), (0, -WALL, 0), (0, 0, -WALL)):
            core ^= body.translate(list(v))
        y = s.plate_half - 1.2                           # upright side walls under the plate's edges
        cavity = core ^ box(s.x0, s.x1, -y, y, s.floor, s.z_cut)
        # the throat: straight down from the cut, so the tongues meet upright walls
        section = cavity.slice(s.z_cut - THROAT)
        if section.is_empty():
            raise ValueError(f'{car.name}: no cabin under the roof at z {s.z_cut:.1f}')
        tx0, ty0, tx1, ty1 = section.bounds()
        # where an end of the body leans in, pull that end of the cabin back until its wall stands upright
        s.x0, s.x1 = max(s.x0, tx0 + 0.05), min(s.x1, tx1 - 0.05)
        cavity ^= box(s.x0, s.x1, -100, 100, -100, 100)
        section = cavity.slice(s.z_cut - THROAT)
        tx0, ty0, tx1, ty1 = section.bounds()
        cavity = (cavity ^ box(-200, 200, -100, 100, -100, s.z_cut - THROAT)) + section.extrude(THROAT + 2.0).translate([0, 0, s.z_cut - THROAT])
        s.half = min(ty1, -ty0)
        openings = None
        for pts in s.windows:
            man = poly(pts).extrude(120).rotate([90, 0, 0]).translate([0, 60, 0])
            openings = man if openings is None else openings + man
        if openings is not None:                             # never past the cabin ends, or a window would cut through the screen
            openings ^= box(s.x0, s.x1, -100, 100, -100, 200)
        # the roof comes off flat over the cabin, and a little past its ends as the ledge the plate lies on
        cut = box(s.plate_x0, s.plate_x1, -100, 100, s.z_cut, 200) + cavity
        if openings is not None:
            cut += openings
        open_body = body - cut
        for g in inlays:                                     # no window glass left hanging where the window is now open
            inlays[g] -= cut
        inside = None
        for man in s.interior(s):
            inside = man if inside is None else inside + man
        room = cavity ^ box(-200, 200, -100, 100, -100, s.z_cut - HEADROOM)
        inside ^= room + room.translate([0, 0, -0.2])
        car.inside = inside
        car.roof_plate = s.roof_plate(car)
        return open_body + inside

    def roof_plate(s, car):
        x0, x1, w, c = s.plate_x0 + 0.1, s.plate_x1 - 0.1, s.plate_half, PLATE_CHAMFER
        lo, hi = pill(x0, x1, -w, w, 1.6), pill(x0 + c, x1 - c, -w + c, w - c, 1.3)
        plate = stack((s.z_cut, lo), (s.roof - c, lo), (s.roof, hi))
        half = min(s.half, w) - 1.4
        for end, sg in ((s.x1, 1), (s.x0, -1)):              # a tongue at each end of the cabin, with two crush ribs
            face = end - sg * TONGUE_GAP
            a, b = sorted((face, face - sg * TONGUE_T))
            plate += stack((s.z_cut - TONGUE_D, pill(a + 0.3, b - 0.3, -half + 0.4, half - 0.4, 0.2)),
                           (s.z_cut - TONGUE_D + 0.4, pill(a, b, -half, half, 0.3)), (s.z_cut + 0.1, pill(a, b, -half, half, 0.3)))
            for y in (-half * 0.55, half * 0.55):
                a, b = sorted((face - sg * 0.1, face + sg * TONGUE_RIB))
                plate += box(a, b, y - 0.5, y + 0.5, s.z_cut - TONGUE_D + 0.5, s.z_cut - 0.1)
        if car.mount:
            plate -= mount_socket(car.mount[0], s.roof)
        return plate
