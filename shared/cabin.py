#!/usr/bin/env python3
"""See-through versions of a car: the side windows are cut open into a modelled cabin, under the car's own roof.

A car that offers one has `build(open_top=False)`: with open_top it sets `car.cabin`, and Car.build() calls Cabin.apply()
before it cuts the snap-in bearings, so the roof over each clip is checked against the cabin floor like any other skin.

Each opening is the car's own black side window, cut straight through the wall: same outline, taken from the glass inlay.
The window tops are therefore bridges. Inside, columns on the centre line flare into the ceiling at PITCH (47 degrees)
or steeper, so only short flat spans are left between them and the walls.

All numbers are printed millimetres. x = front, y = left, z = up.
"""
import math
from garage import CS, M, POCKET_ROOF, POST_L, POST_W, SOCKET_DEPTH, box, clip_pocket, m3, poly

WALL = 1.6             # body left round the cabin
ROOF_T = 1.2           # body left above it, at least: six layers
PITCH = 1.07           # rise over run of every sloping face inside: tan(47 degrees)
POST_R = 1.4           # radius of a ceiling column
GRAZE = 0.15           # a window cut is this much larger all round than the glass it replaces
REACH = 2.0            # how far inside the half width each window cut starts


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
def side_glass(glass, half):
    """The black side windows: (side, piece) for every thin piece of glass inlay on the car's flanks."""
    for piece in glass.decompose():
        x0, y0, z0, x1, y1, z1 = piece.bounding_box()
        if abs(y0 + y1) / 2 > 0.9 * half and y1 - y0 < 3.0 and piece.volume() > 0.5:
            yield math.copysign(1.0, y0 + y1), piece


class Cabin:
    """half: half width of the cabin. ends: (rear, front) of it. floor, ceiling: its heights. posts: x of each ceiling
    column. drop: how far below the ceiling a column starts to flare. interior: a function of this Cabin returning the
    solids that stand on the floor."""

    def __init__(s, half, ends, floor, ceiling, posts, drop, interior, rows=0.0):
        s.half, (s.x0, s.x1), s.floor, s.ceiling = half, ends, floor, ceiling
        s.posts, s.drop, s.interior, s.rows = posts, drop, interior, rows

    def apply(s, car, body, inlays):
        """Returns the open body and sets car.inside (the interior solids)."""
        q = car.k[1] / car.k[2]                              # a car narrowed for the track gets a cabin narrowed as much
        drawn, s.half = s.half, s.half * q
        core = body
        for v in ((WALL, 0, 0), (-WALL, 0, 0), (0, WALL, 0), (0, -WALL, 0), (0, 0, -ROOF_T)):
            core ^= body.translate(list(v))
        cavity = core ^ box(s.x0, s.x1, -s.half, s.half, s.floor, s.ceiling)
        cut = cavity
        s.top = s.floor                                      # the highest window top
        for side, piece in side_glass(inlays['glass'], s.half):
            seen = piece.rotate([-90, 0, 0]).project()       # the window as seen from the side, in (x, z)
            outline = seen.offset(GRAZE, m3.JoinType.Miter)  # a hair over, so no feather edge of the old recess is left
            prism = outline.extrude(120).rotate([90, 0, 0]).translate([0, 60, 0])
            near, far = sorted((side * (s.half - REACH), side * 100))     # from well inside, so no skin is left behind
            cut += prism ^ box(-200, 200, near, far, -100, 200)
            s.top = max(s.top, piece.bounding_box()[5])
        for g in inlays:                                     # no window glass left hanging where the window is now open
            inlays[g] -= cut
        inside = None
        s.half = drawn                                       # the interior is drawn in the full width, then narrowed with the cabin
        fitted = [man.scale([1, q, 1]) for man in [*s.interior(s), *s.axle_boxes(car), *s.ceiling_supports()]]
        for man in [*fitted, *s.socket_column(car, cut)]:
            inside = man if inside is None else inside + man
        space = cavity + cavity.translate([0, 0, -0.2]) + cavity.translate([0, 0, 0.2])    # overlap floor and ceiling
        car.inside = inside ^ space ^ body
        return body - cut + car.inside

    def ceiling_supports(s):
        """Columns that flare into the ceiling, and a sloped fillet along each wall above the windows."""
        z = s.ceiling
        r = POST_R + s.drop / PITCH
        for x in s.posts:
            for y in {s.rows, -s.rows}:
                yield stack((s.floor - 0.1, ring(POST_R, 8, x, y)), (z - s.drop, ring(POST_R, 8, x, y)), (z, ring(r, 8, x, y)), (z + 0.3, ring(r, 8, x, y)))
        low = s.top + 0.1
        if z - low > 0.4:
            run = (z - low) / PITCH
            for side in (-1, 1):
                pts = [(x, side * y, zz) for x in (s.x0, s.x1) for y, zz in ((s.half + 0.2, low), (s.half + 0.2, z + 0.3), (s.half - run, z + 0.3), (s.half - run, z), (s.half, low))]
                yield M.hull_points(pts)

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
