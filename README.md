# Toy Car Collection

3D-printable toy cars in low-poly retro and cyber styles, built to play like die-cast toys. Each car is three prints: a body and two one-piece wheelsets that snap in from below. No baseplate, no screw, no glue. Wheels spin freely, bodies survive being dropped, and nothing small can come off.

Eleven cars and four push-on add-on parts are modelled. Seven are print-checked. Four newer retro icons are modelled: two of them pass the digital print check, and Boxer 73 and Origami are waiting on a test print to clear their `review` verdict. Nothing has been logged as test-printed yet, so the wheel clearances and the snap fit are still CAD values. Print the two coupons in [`shared/test-prints/`](shared/test-prints/) first.

## What is in here

| Path | What lives there |
| --- | --- |
| [`cars/`](cars/) | One folder per car: parametric source, STL/3MF exports, renders, print check |
| [`shared/`](shared/) | The wheel and axle system, the family constants every car uses, and the [add-on parts](shared/addons/) |
| [`app/`](app/) | The showcase app for the collection |
| [`docs/`](docs/) | Design rules, print settings, and the print check every car must pass |

## The family

Every car in the collection follows the same rules, so they look and play like one set.

- **Shared scale.** Cars share one scale, one wheel size range, and one axle system, all defined once in [`shared/`](shared/).
- **Wheels that snap in and spin.** A wheelset is one print: a 9 mm axle with a wheel fused on each end. It clicks into a spring clip that is part of the body. Clearances and the snap must be proven on a test print before a car relies on them.
- **Hollow from the slicer.** Bodies are solid in CAD and printed with lightning infill, which is what saves time and filament. The profiles are in [`shared/print-profiles/`](shared/print-profiles/).
- **Kid-safe by design.** No sharp edges, no small detachable parts, sturdy walls. See [`docs/design-rules.md`](docs/design-rules.md).
- **Print checked.** A car is not done until it passes the print check and has STL/3MF exports and print settings. See [`docs/print-check.md`](docs/print-check.md).
- **Style language.** Low-poly facets, retro and cyber silhouettes, and a consistent colour, material, and finish palette.

## Cars

| Car | Style | Status |
| --- | --- | --- |
| [Comet](cars/comet/) | retro fastback coupe | `print-checked` |
| [Pebble](cars/pebble/) | retro microbus | `print-checked` |
| [Mesa](cars/mesa/) | retro pickup | `print-checked` |
| [Dart](cars/dart/) | retro wedge sports car | `print-checked` |
| [Vektor](cars/vektor/) | cyber wedge racer | `print-checked` |
| [Hexa](cars/hexa/) | cyber rover | `print-checked` |
| [Pod](cars/pod/) | cyber shuttle | `print-checked` |
| [Boxer 73](cars/boxer/) | retro rear-engined coupe | `modelled` (print check: review) |
| [Origami](cars/origami/) | retro wedge coupe | `modelled` (print check: review) |
| [Wangan GT](cars/wangan/) | retro grand tourer | `modelled` (print check: pass) |
| [Touge](cars/touge/) | retro boxy hatch | `modelled` (print check: pass) |

Status is one of `concept`, `modelled`, `print-checked`, or `printed`. The meaning of each is in [`docs/print-check.md`](docs/print-check.md).

## Adding a car

1. Copy [`cars/_template/`](cars/_template/) to `cars/<car-name>/`, using a lowercase name with dashes, such as `cars/retro-coupe/`.
2. Put the parametric source in `src/`, and use the wheel and axle system from `shared/` instead of redefining it.
3. Export STL and 3MF into `exports/` and renders into `renders/`.
4. Run the print check and save the evidence in `print-check/`.
5. Fill in `car.json` and add the car to the table above.

The full walkthrough is in [`cars/README.md`](cars/README.md).

## Tools

- **SketchMonkey** for concepts and colour, material, and finish direction. The lower cladding, floating bumpers and chin vents on the seven print-checked cars were picked from its concept sketches.
- **[3DJ](https://www.3dj.app) CAD** for the body shells of the seven print-checked cars (B-Rep solids with STEP exports), and Python with `manifold3d` in [`shared/garage.py`](shared/garage.py) for the wheel and axle system and the details cut into them.
- **Turntable** for 3D viewing and renders.
- **Print confirm** for the print check on every car, or `scripts/print_check.py` for the same evidence pack from the repo.

## Safety

These are hobby prints, not certified toys. The design rules aim for kid-safe parts, but nothing here has been tested against EN 71, ASTM F963, or any other toy safety standard. Print quality varies between printers and materials, so inspect every print before handing it to a child, check it again from time to time, and keep the cars away from children under three.

## License

- **Car designs** (everything in `cars/`, `shared/`, and `docs/`) are licensed under [CC BY-NC-SA 4.0](LICENSES/CC-BY-NC-SA-4.0.txt). Print them, share them, and remix them with credit. Selling prints or files needs permission.
- **Code** (`app/` and `scripts/`) is licensed under [MIT](LICENSES/MIT.txt).

The details are in [`LICENSE`](LICENSE).
