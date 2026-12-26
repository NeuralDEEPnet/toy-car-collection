#!/usr/bin/env python3
"""See-through versions of a car: the side windows are cut open into a modelled cabin, under the car's own roof.

A car that offers one has `build(open_top=False)`: with open_top it sets `car.cabin`, and Car.build() calls Cabin.apply()
before it cuts the snap-in bearings, so the roof over each clip is checked against the cabin floor like any other skin.

The body keeps its roof, screens and everything on them. Nothing inside hangs: there is no flat ceiling. Each window is a
pointed arch that runs right across the car as a vault, and one more pointed vault (the aisle) runs from front to back
under the ribs left between them. Every face over the cabin is PITCH (47 degrees) or steeper, so it prints without a
bridge or a support. A cabin is only ever a union of such shapes, which keeps that true wherever they cross.

All numbers are printed millimetres. x = front, y = left, z = up.
"""
import math
from garage import CS, M, POCKET_ROOF, POST_L, POST_W, SOCKET_DEPTH, box, clip_pocket, m3, poly

WALL = 1.6             # body left round the cabin
ROOF_T = 1.2           # body left above it, at least: six layers
PITCH = 1.07           # rise over run of every ceiling face: tan(47 degrees)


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
    slot = [(1.45, 1.4), (3.0, 1.4), (3.0, 3.8), (1.45, 2.1)]                 # its top slopes, so nothing bridges it
    head -= M.hull_points([(x + u * s * f, y + side * 1.4 * s, h + v * s) for u, v in slot for side in (-1, 1)])
    man = torso + head
    if ears:
        for side in (-1, 1):
            man += stack((h + 2.4 * s, ring(0.9 * s, 6, x, y + side * 1.1 * s)), (h + 4.1 * s, ring(0.45 * s, 6, x, y + side * 1.3 * s)))
        snout = [(0.0, -0.2), (1.0, -0.2), (2.7, 1.7), (2.7, 2.0), (1.4, 2.0), (0.0, 1.2)]     # flares up at 48 degrees
        man += M.hull_points([(x + u * s * f, y + side * 0.9 * s, h + v * s) for u, v in snout for side in (-1, 1)])
    return man


def steering_wheel(x, y, floor, z, r=2.4):
    """A wheel on a column, rim up: a disc on a cone, with three spokes left by two grooves."""
    col = stack((floor - 0.1, ring(1.1, 10, x, y)), (z - 0.3 - PITCH * (r - 1.1), ring(1.1, 10, x, y)))
    disc = stack((z - 0.3 - PITCH * (r - 1.1), ring(1.1, 16, x, y)), (z - 0.3, ring(r, 16, x, y)), (z + 0.4, ring(r - 0.3, 16, x, y)))
    groove = CS([ring(r - 0.95, 24, x, y)]) - CS([ring(0.7, 12, x, y)])
    for a in (math.pi / 2, math.pi * 7 / 6, math.pi * 11 / 6):
        groove -= poly([(x + rr * math.cos(a) - w * math.sin(a), y + rr * math.sin(a) + w * math.cos(a)) for rr, w in ((0, -0.45), (r, -0.45), (r, 0.45), (0, 0.45))])
    return col + disc - groove.extrude(2.0).translate([0, 0, z - 0.2])


def dash(x0, x1, half, floor, z):
    """The dashboard: a solid shelf against the front wall with a raised screen and two round dials."""
    man = block(x0, x1, -half, half, floor - 0.1, z, 0.6)
    man += block(x0 + 0.2, x0 + 1.4, -3.0, 3.0, z - 0.7, z + 0.9, 0.3)
    for side in (-1, 1):
        man += stack((z - 0.7, ring(1.1, 10, x0 + 1.2, side * (half - 2.0))), (z + 0.6, ring(0.8, 10, x0 + 1.2, side * (half - 2.0))))
    return man


def table(x, floor, z, r=4.0):
    """A hex table on a fat post with a faceted data crystal on it."""
    under = z - 0.6 - 1.2 * (r - 1.6)                    # a hex cone, 45 degrees or steeper on its flats and edges
    post = stack((floor - 0.1, ring(1.6, 6, x)), (under + 0.2, ring(1.6, 6, x)))
    top = stack((under, ring(1.6, 6, x)), (z - 0.6, ring(r, 6, x)), (z, ring(r - 0.3, 6, x)))
    gem = stack((z - 0.1, ring(1.2, 6, x)), (z + 1.2, ring(2.1, 6, x)), (z + 2.6, ring(1.2, 6, x)), (z + 3.3, ring(0.5, 6, x)))
    return post + top + gem


def parcel(x, y, floor, sx=5.0, sy=4.0, h=3.0):
    """Cargo: a strapped crate."""
    man = block(x - sx / 2, x + sx / 2, y - sy / 2, y + sy / 2, floor - 0.1, floor + h, 0.5)
    return man - box(x - 0.5, x + 0.5, y - sy, y + sy, floor + h - 0.45, floor + h + 1)


# ---------------- the cut ----------------
def window(x0, x1, sill, apex, peak=None):
    """A side window: a pointed arch from x0 to x1 above the sill. peak is where the point sits, mid-window if not given."""
    return (x0, x1, sill, apex, (x0 + x1) / 2 if peak is None else peak)


def vault(pane, z0):
    """The window as a prism across the whole car, from height z0 up to its point."""
    x0, x1, _, apex, peak = pane
    pts = [(x0, -50), (x1, -50), (x1, apex - PITCH * (x1 - peak)), (peak, apex), (x0, apex - PITCH * (peak - x0))]
    return poly(pts).extrude(120).rotate([90, 0, 0]).translate([0, 60, 0]) ^ box(-100, 100, -100, 100, z0, 100)


class Cabin:
    """half: half width of the cabin. ends: (rear, front) of it. floor: its height. windows: side openings from window().
    aisle: (half width, apex) of the vault down the middle, which must stay under the add-on socket. interior: a function
    of this Cabin returning the solids that stand on the floor."""

    def __init__(s, half, ends, floor, windows, aisle, interior):
        s.half, (s.x0, s.x1), s.floor = half, ends, floor
        s.windows, s.aisle, s.interior = windows, aisle, interior

    def apply(s, car, body, inlays):
        """Returns the open body and sets car.inside (the interior solids)."""
        core = body
        for v in ((WALL, 0, 0), (-WALL, 0, 0), (0, WALL, 0), (0, -WALL, 0), (0, 0, -ROOF_T)):
            core ^= body.translate(list(v))
        a, apex = s.aisle
        eaves = apex - PITCH * a
        room = poly([(-a, -50), (a, -50), (a, eaves), (0, apex), (-a, eaves)]).extrude(s.x1 - s.x0).rotate([90, 0, 90]).translate([s.x0, 0, 0])
        for pane in s.windows:
            room += vault(pane, s.floor)
        cavity = room ^ core ^ box(s.x0, s.x1, -s.half, s.half, s.floor, 100)
        cut = cavity
        for pane in s.windows:
            cut += vault(pane, pane[2]) ^ box(s.x0, s.x1, -100, 100, -100, 200)      # never past the cabin ends, into a screen
        for g in inlays:                                     # no window glass left hanging where the window is now open
            inlays[g] -= cut
        inside = None
        for man in [*s.interior(s), *s.axle_boxes(car), *s.socket_column(car, cut)]:
            inside = man if inside is None else inside + man
        space = cavity + cavity.translate([0, 0, -0.2]) + cavity.translate([0, 0, 0.2])    # overlap floor and ceiling
        car.inside = inside ^ space ^ body
        return body - cut + car.inside

    def socket_column(s, car, cut):
        """Where the cabin would reach into the body the add-on socket needs, a column stands on the floor and flares
        out to carry it, no face of the flare flatter than PITCH."""
        if not car.mount:
            return
        x, roof = car.mount
        under = roof - SOCKET_DEPTH - ROOF_T
        a, b = POST_L / 2 + 1.0, POST_W / 2 + 1.0
        if (cut ^ box(x - a, x + a, -b, b, under, 100)).volume() < 0.01:
            return
        foot = pill(x - 3.0, x + 3.0, -1.7, 1.7, 0.3)
        flare = PITCH * max(a - 3.0, b - 1.7)
        top = pill(x - a, x + a, -b, b, 0.3)
        yield stack((s.floor - 0.1, foot), (under - flare, foot), (under, top), (roof, top))

    def axle_boxes(s, car):
        """A low box across the floor over each spring clip. Without it the floor would press the pointed roof of the
        clip's air pocket down into two flat caps, which are bridges."""
        air = clip_pocket()[0].offset(POCKET_ROOF + 0.4, m3.JoinType.Round, 2.0, 24)
        for x, r in car.axles:
            hood = air.translate([x, r]) ^ CS.square([200, 100]).translate([-100, s.floor - 0.1])
            if hood.area() > 0.1:
                yield hood.extrude(2 * s.half).rotate([90, 0, 0]).translate([0, s.half, 0])
