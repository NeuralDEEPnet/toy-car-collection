# Add-on parts

Optional parts that push onto the low roof post every car carries. One mount, so every add-on fits every car.

| Add-on | Size (mm) | Prints | Print check |
| --- | --- | --- | --- |
| Cargo box | 50.0 × 34.0 × 11.5 | socket down | pass |
| Roof deck | 46.0 × 34.0 × 9.6 | socket down | pass |
| Rally lights | 34.0 × 44.0 × 13.0 | socket down | pass |
| Surfboard | 71.0 × 20.0 × 8.2 | upside down | pass |

## The mount

- Post on the car roof: 12 × 7 mm, 3.5 mm tall, chamfered top. Defined once in [`../garage.py`](../garage.py) as `mount_post()`.
- Socket in the add-on: `mount_socket()`, 0.2 mm clearance per side with four crush ribs standing 0.3 mm proud, so the part goes on with a light press and comes off with a pull.
- **Untested.** The fit is a CAD value until a print is logged in [`../README.md`](../README.md). If it is too tight on your printer, scale the add-on 101 to 102% in X and Y.

## Rules for a new add-on

- One socket, nothing else touching the car, so it cannot scratch or jam.
- Prints flat with no supports. A part with a flat top can print upside down with an open socket.
- No edge thinner than 2 mm and no points.
- Too big to be a small part: over 57 mm long, or over 32 mm in two directions. These are sized for children of five and up, not under three.
- Add it to `addons.py` and `addons.json`, run the print check, and save the evidence in `print-check/`.

`addons.json` is the catalogue the showcase reads. It carries `tier` and `price` fields so add-ons can be offered separately later; no payment exists today.
