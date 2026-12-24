# Working in this repository

This repo holds a collection of 3D-printable toy cars and their showcase app. Read [`README.md`](README.md) for the layout. The repository is public, so keep private details out of files, commits, and pull requests.

## Rules that always apply

- **One wheel and axle system.** Cars use the one in `shared/`. Never redefine wheel, axle, or clearance values inside a car folder. If a car needs a different value, change it in `shared/` and re-check every car that uses it.
- **Kid-safe by design, for ages three and over.** Follow `docs/design-rules.md`: no sharp edges, sturdy walls, and no wheel that can come off its axle. At die-cast size a loose wheelset and every roof add-on is a small part, so every car page, `car.json` and the showcase say ages three and over. Nothing else small may come off, and the car itself stays at least 66 mm long.
- **No car is done without a print check.** Follow `docs/print-check.md`, save the evidence in `cars/<name>/print-check/`, and only then set `status` to `print-checked` in `car.json`.
- **Clearances are measured, not guessed.** A clearance counts as tested only after a physical test print, logged in `shared/README.md`. Until then, mark it as untested wherever it is written down.
- **Every car ships with exports and settings.** STL and 3MF in `exports/`, print settings in `car.json`.
- **Ask before any paid print quote or order.**

## Conventions

- Car folders are lowercase with dashes: `cars/retro-coupe/`.
- Exports are named `<car-name>-<part>.<ext>`, such as `retro-coupe-body.stl`. A print-in-place car that is one piece uses `<car-name>.stl`.
- Keep `car.json` and the table in `README.md` in step with the car's real status.
- Meshes and renders are committed as plain binary files. Keep each file small, and do not commit sliced G-code, which is printer-specific.
- Licensing follows the path: `cars/`, `shared/`, and `docs/` are CC BY-NC-SA 4.0, and `app/` and `scripts/` are MIT. See `LICENSE`.
