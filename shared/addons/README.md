# Add-on parts

Optional parts that push into the flush roof socket every car carries. One mount, so every add-on fits every car.

![Every add-on on a car](renders/addons-on-cars.png)

| Add-on | Size (mm) | Print check | Slicer estimate |
| --- | --- | --- | --- |
| Cargo box | 36.0 × 24.5 × 10.2 | pass | 13 min, 3.5 g |
| Roof deck | 33.1 × 24.5 × 6.9 | pass | 9 min, 2.7 g |
| Rally lights | 21.6 × 31.7 × 11.2 | pass | 13 min, 3.2 g |
| Surfboard | 51.1 × 14.4 × 5.0 | pass | 6 min, 1.8 g |
| Scout drone | 33.7 × 31.4 × 9.8 | pass | 14 min, 2.4 g |
| Jet boosters | 25.9 × 20.6 × 12.2 | pass | 12 min, 2.7 g |
| Radar disc | 24.5 × 24.5 × 9.8 | pass | 11 min, 1.9 g |
| Battery cooler | 23.0 × 18.7 × 10.5 | pass | 11 min, 2.1 g |
| Light bar | 12.1 × 28.8 × 9.5 | pass | 9 min, 1.7 g |
| Race wing | 15.1 × 34.3 × 11.2 | pass | 11 min, 2.0 g |
| Spare wheel | 17.9 × 17.9 × 9.5 | pass | 9 min, 1.2 g |
| Kayak | 44.6 × 12.4 × 8.5 | pass | 8 min, 1.9 g |

All of them print flat top down with the peg up, no supports. Sizes are printed sizes with the peg. Like the cars, the add-ons are drawn at master size and built at `SCALE` from [`../garage.py`](../garage.py); the peg and the socket are real millimetres and do not scale.

**Small parts.** At die-cast size every add-on fits the small parts cylinder, and an add-on is made to come off. They are for children of three and over. Leave them off a car that a younger child could get hold of.

## The mount

- Socket in the car roof: a flush pocket 8.4 × 5.4 mm and 3 mm deep, open to the top so it prints with nothing to bridge. Defined once in [`../garage.py`](../garage.py) as `mount_socket()`. Four crush ribs stand 0.3 mm into it.
- Peg under the add-on: `mount_peg()`, 8 × 5 mm and 2.6 mm long with a chamfered tip. It goes in with a light press and comes out with a pull.
- **Untested.** The fit is a CAD value until a print is logged in [`../README.md`](../README.md). If it is too tight on your printer, scale the add-on 101 to 102% in X and Y.

## Rules for a new add-on

- One peg, nothing else touching the car, so it cannot scratch or jam.
- A flat top, widening upward from the peg, so it prints upside down with no supports.
- No edge thinner than 1.4 mm at printed size, which is 2 mm on the master drawing, and no points.
- An add-on that sits on a 35 mm wide roof cannot be too big to be a small part: that would take 57 mm of length, or 32 mm in two directions. So every add-on is treated as a small part, for children of three and over, and says so in `addons.json`.
- Recesses take a second colour. An add-on returns its solid and its recesses, `dent()` in the flat top and `side_dent()` in a side, whose walls lean 50° so they print over nothing. Keep them few and wide, none under 3.2 mm on the master drawing, and keep their total area small: the flat floor of a recess in the top is a bridge while it prints. `colours` in `addons.json` says what colour each takes in the showcase: a hex, or one of the car's own colours.
- Add it to `addons.py` and `addons.json`, run `python3 scripts/print_check.py --addons`, which saves the evidence in `print-check/`, and `python3 scripts/addon_fit.py`, which sets it on every roof and reports any car it touches.

`addons.json` is the catalogue the showcase reads. It carries `tier` and `price` fields so add-ons can be offered separately later; no payment exists today.
