# Cars

One folder per car. Each folder holds everything needed to understand, rebuild, and print that car.

## Folder layout

```
cars/<car-name>/
├── car.json        name, style, status, dimensions, print settings, print check result
├── README.md       short description and anything a printer should know
├── src/            parametric source (Python on shared/garage.py, a 3DJ CAD body shell, or OpenSCAD)
├── exports/        STL and 3MF, plus STEP or GLB when available
├── renders/        still renders and turntable clips
└── print-check/    evidence from the print check
```

Start from [`_template/`](_template/), which has this layout ready to copy.

## Naming

- The folder name is the car's slug: lowercase with dashes, such as `retro-coupe` or `cyber-wedge`.
- Exports are named `<car-name>-<part>.<ext>`, such as `retro-coupe-body.stl` and `retro-coupe-wheel.stl`.
- A car that prints in place as one piece uses `<car-name>.stl` and `<car-name>.3mf`.
- Renders are named for the view: `<car-name>-hero.png`, `<car-name>-side.png`, `<car-name>-turntable.mp4`.

## Steps for a new car

1. **Concept.** Settle the silhouette, style, and colours. Set `status` to `concept` in `car.json`.
2. **Model.** Build the parametric source in `src/`. Take the scale, wheels, axles, and clearances from [`../shared/`](../shared/). Follow [`../docs/design-rules.md`](../docs/design-rules.md). Set `status` to `modelled`.
3. **Export.** Write STL and 3MF into `exports/`, oriented the way they should sit on the print bed.
4. **Render.** Put at least one hero render in `renders/`.
5. **Print check.** Run the check in [`../docs/print-check.md`](../docs/print-check.md), save the evidence in `print-check/`, and record the verdict in `car.json`. When it passes, set `status` to `print-checked`.
6. **Print.** After a real print passes the physical test, record the result in `car.json` and set `status` to `printed`.
7. **List it.** Add the car to the table in the top-level [`README.md`](../README.md).

## car.json

The fields are shown in [`_template/car.json`](_template/car.json). The showcase app reads this file, so keep it accurate.

| Field | Meaning |
| --- | --- |
| `name`, `slug` | Display name and folder name |
| `style` | `retro`, `cyber`, `tuner`, `monster` or `truck` |
| `status` | `concept`, `modelled`, `print-checked`, or `printed` |
| `summary` | One line for the showcase |
| `dimensions_mm` | Overall length, width, and height |
| `scale` | The printed size over the master drawing, from `SCALE` in `shared/garage.py` |
| `ages` | The youngest age the car is for, and which of its parts are small parts when loose |
| `wheels` | Which wheel from `shared/` the car uses and how the axle is held |
| `parts` | Every printable file, and whether it prints in place |
| `print_settings` | Settings for this car. Anything left out falls back to [`../docs/print-settings.md`](../docs/print-settings.md) |
| `print_check` | Verdict (`pass`, `review`, or `fail`), date, and the evidence file |
| `physical_test` | Whether it has been printed, and how the wheels and body held up |
| `colours` | Suggested filament colours |
