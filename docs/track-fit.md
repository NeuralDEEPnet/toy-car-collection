# Track fit

The normal cars are built to run in the common orange die-cast track, with its launchers, boosters and loops. `Car.build()` in [`../shared/garage.py`](../shared/garage.py) does it for every car, so a new car fits without extra work.

**Status: CAD only.** Earlier, wider prints (34 to 37 mm) sat in a real launcher with their mirrors over the walls. Nothing has been run on a track at the size below. A car counts as tested only after it has.

## The limits

| Limit | Value | Where it comes from |
| --- | --- | --- |
| Widest point (`TRACK_W`) | 32.0 mm | Racing groups allow 32.5 mm (a New Zealand collectors' club) and 33 mm (the 3DBotMaker rules). Not measured on our own track |
| Length (`TRACK_L`) | 80 mm | The 3DBotMaker rules allow 82 mm |
| Loop (`LOOP_R`) | 95 mm radius | Our own target, with 0.3 mm to spare. Loop sizes differ between sets: measure yours |
| Lean of the chin and tail (`LOOP_RAKE`) | 48° | Steep enough to print without supports |

A car drawn wider than the limit is narrowed across its width only; its length, height, wheels, axle, bearing and clip keep their real sizes. Tyres are 4.6 mm wide, so the clip keeps enough axle between the wheels. The big wheels of the monster trucks are far too wide for track, on purpose.

## The cars

| Car | Width (mm) | Length (mm) | Height (mm) | Tightest loop, radius (mm) |
| --- | --- | --- | --- | --- |
| apex | 32.0 | 73.9 | 35.3 | 89 |
| boxer | 32.0 | 73.8 | 26.4 | 89 |
| comet | 32.0 | 71.2 | 27.1 | 89 |
| dart | 32.0 | 71.7 | 25.5 | 89 |
| hexa | 32.0 | 75.2 | 35.0 | 82 |
| kaido | 32.0 | 76.1 | 31.0 | 89 |
| longhaul | 32.0 | 121.8 | 44.6 | no loops |
| mesa | 32.0 | 74.5 | 29.5 | 89 |
| origami | 32.0 | 70.5 | 21.2 | 89 |
| pebble | 32.0 | 72.1 | 36.9 | 89 |
| pod | 32.0 | 70.1 | 34.1 | 89 |
| touge | 32.0 | 73.3 | 24.6 | 89 |
| vektor | 32.0 | 72.1 | 28.1 | 89 |
| wangan | 32.0 | 73.4 | 22.8 | 89 |

Take roof add-ons off for loops and tunnels. Long Haul fits the width and is for straights.

## Check it

`python3 scripts/track_fit.py` measures every built car and fails if one is too big.

Printed cars weigh 18 to 25 g, less than most die-cast cars, so they leave a launcher fast but carry less speed up a loop. If one falls out of a loop, print the body with more infill before changing the shape.

On a real track, try in this order: the car rolls through a straight by its own weight, round a bend, out of the launcher, through a booster, then through a loop. Write down which step fails.
