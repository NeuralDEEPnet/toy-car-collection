# Add-on parts

Optional parts that push into the flush roof socket every car carries. One mount, so every add-on fits every car.

| Add-on | Size (mm) | Prints | Print check |
| --- | --- | --- | --- |
| Cargo box | 50.0 × 34.0 × 14.0 | flat top down, peg up | pass |
| Roof deck | 46.0 × 34.0 × 9.5 | flat top down, peg up | pass |
| Rally lights | 34.0 × 44.0 × 13.9 | flat top down, peg up | pass |
| Surfboard | 71.0 × 20.0 × 6.9 | flat top down, peg up | pass |

## The mount

- Socket in the car roof: a flush pocket 12.4 × 7.4 mm and 3.9 mm deep, open to the top so it prints with nothing to bridge. Defined once in [`../garage.py`](../garage.py) as `mount_socket()`. Four crush ribs stand 0.3 mm into it.
- Peg under the add-on: `mount_peg()`, 12 × 7 mm and 3.5 mm long with a chamfered tip. It goes in with a light press and comes out with a pull.
- **Untested.** The fit is a CAD value until a print is logged in [`../README.md`](../README.md). If it is too tight on your printer, scale the add-on 101 to 102% in X and Y.

## Rules for a new add-on

- One peg, nothing else touching the car, so it cannot scratch or jam.
- A flat top, widening upward from the peg, so it prints upside down with no supports.
- No edge thinner than 2 mm and no points.
- Too big to be a small part: over 57 mm long, or over 32 mm in two directions. These are sized for children of five and up, not under three.
- Add it to `addons.py` and `addons.json`, run the print check, and save the evidence in `print-check/`.

`addons.json` is the catalogue the showcase reads. It carries `tier` and `price` fields so add-ons can be offered separately later; no payment exists today.
