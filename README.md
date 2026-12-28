# Toy Car Collection

3D-printable toy cars in low-poly retro and cyber styles, built to play like die-cast toys and sized like them: about 74 mm long (the giant-wheel trucks are about 100 mm and the long truck is 122 mm). Most cars are three prints: a body and two one-piece wheelsets that snap in from below. No baseplate, no screw, no glue. Wheels spin freely, bodies survive being dropped, and no wheel can come off its axle. For children of three and over: at this size a wheelset that is pulled out is a small part.

Nineteen vehicles and twelve push-on add-on parts are modelled, and every one has been through the digital print check. Thirteen pass; Apex and the five monster trucks read `review` for thin edges, explained on their pages. Four cars are retro tributes to the shapes of well-known classics, seven are cyberpunk takes on everyday kinds of car, two are extreme street tuners, five are monster trucks and one is a long truck. Origami passes the overhang gate, and Wangan GT the wall gate, with little to spare, so watch their first prints. Nothing has been logged as test-printed at this size, so the wheel clearances and the snap fit are still CAD values. Print the two coupons in [`shared/test-prints/`](shared/test-prints/) first: together they take about half an hour.

## See inside

![Three cars with open side windows and modelled cabins](docs/see-through-cars.png)

Touge, Pebble and Pod also come in a see-through version: the same car with its black side windows cut open, in the same shape, into a cabin with seats and little robots. It is still three prints. Not test-printed yet.

## What is in here

| Path | What lives there |
| --- | --- |
| [`cars/`](cars/) | One folder per car: parametric source, STL/3MF exports, renders, print check |
| [`shared/`](shared/) | The wheel and axle system, the family constants every car uses, and the [add-on parts](shared/addons/) |
| [`app/`](app/) | The showcase app for the collection |
| [`docs/`](docs/) | Design rules, print settings, and the print check every car must pass |

## The family

Every car in the collection follows the same rules, so they look and play like one set.

- **Shared scale.** Cars share one scale, one wheel size range, and one axle system, all defined once in [`shared/`](shared/). The cars are drawn at a master size of about 100 mm and built at 0.72 of it, which makes them 70 to 77 mm long, the size of a common die-cast car. Only the styling shrinks: the axle, the bearing and the snap are cut in at their own real sizes.
- **Wheels that snap in and spin.** A wheelset is one print: a 7 mm axle with a wheel fused on each end, with arrow grooves in the tyres. It clicks into a spring clip that is part of the body, and flat stops keep it from dragging sideways. Clearances and the snap must be proven on a test print before a car relies on them.
- **Made for track.** Every normal car is 32 mm wide at most, for standard orange die-cast track, and shaped to clear loops. See [`docs/track-fit.md`](docs/track-fit.md).
- **Trucks that steer.** Press a monster truck on one side and both axles turn. See [`docs/steering.md`](docs/steering.md).
- **Hollow from the slicer.** Bodies are solid in CAD and printed with lightning infill, which is what saves time and filament. The profiles are in [`shared/print-profiles/`](shared/print-profiles/).
- **Kid-safe by design.** No sharp edges, sturdy walls, and no wheel that can come off its axle. At die-cast size a whole wheelset and every roof add-on is a small part, so the cars are for children of three and over, and a wheelset can be glued in for good. See [`docs/design-rules.md`](docs/design-rules.md).
- **Print checked.** A car is not done until it passes the print check and has STL/3MF exports and print settings. See [`docs/print-check.md`](docs/print-check.md).
- **Style language.** Low-poly facets. Retro tributes are recognizable as the classic they echo, with no names or logos on them. Cyberpunk cars have armour cladding, squared arches and light bars. Tuners, monster trucks and the long truck are bold, exaggerated originals. Mirrors, handles, splitters, lamps, light bars and exhausts are raised shapes that print without supports, all part of the one-piece body, so nothing small can come off. See [`docs/design-rules.md`](docs/design-rules.md).

## Cars

| Car | Style | Status |
| --- | --- | --- |
| [Touge](cars/touge/) | retro eighties hatch coupe | `print-checked` |
| [Boxer 73](cars/boxer/) | retro rear-engined coupe | `print-checked` |
| [Wangan GT](cars/wangan/) | retro nineties grand tourer | `print-checked` |
| [Origami](cars/origami/) | retro wedge supercar | `print-checked` |
| [Comet](cars/comet/) | cyberpunk muscle fastback | `print-checked` |
| [Pebble](cars/pebble/) | cyberpunk microbus | `print-checked` |
| [Mesa](cars/mesa/) | cyberpunk pickup | `print-checked` |
| [Dart](cars/dart/) | cyberpunk wedge sports car | `print-checked` |
| [Vektor](cars/vektor/) | cyberpunk endurance racer | `print-checked` |
| [Hexa](cars/hexa/) | cyberpunk rover | `print-checked` |
| [Pod](cars/pod/) | cyberpunk city shuttle | `print-checked` |
| [Kaido](cars/kaido/) | extreme street tuner coupe | `print-checked` |
| [Apex](cars/apex/) | time-attack tuner hatch | `print-checked` |
| [Stomper](cars/stomper/) | monster pickup, big wheels | `print-checked` |
| [Chomper](cars/chomper/) | dinosaur monster truck, big wheels | `print-checked` |
| [Emberwing](cars/emberwing/) | dragon monster truck, giant wheels | `print-checked` |
| [Ironhorn](cars/ironhorn/) | armoured rhino monster truck, giant wheels | `print-checked` |
| [Big Block](cars/bigblock/) | fifties show truck, blown V8, giant wheels | `print-checked` |
| [Long Haul](cars/longhaul/) | long-nose big rig, three wheelsets | `print-checked` |

Status is one of `concept`, `modelled`, `print-checked`, or `printed`. The meaning of each is in [`docs/print-check.md`](docs/print-check.md).

## Add-ons

![Every add-on on a car](shared/addons/renders/addons-on-cars.png)

Twelve parts push into the one roof socket every car carries, except the three giant-wheel trucks, whose tops are sculpted: a cargo box, a roof deck, rally lights, a surfboard, a scout drone, jet boosters, a radar disc, a battery cooler, a light bar, a race wing, a spare wheel and a kayak. Every one is checked on every roof in CAD. See [`shared/addons/`](shared/addons/).

## Adding a car

1. Copy [`cars/_template/`](cars/_template/) to `cars/<car-name>/`, using a lowercase name with dashes, such as `cars/retro-coupe/`.
2. Put the parametric source in `src/`, and use the wheel and axle system from `shared/` instead of redefining it.
3. Export STL and 3MF into `exports/` and renders into `renders/`.
4. Run the print check and save the evidence in `print-check/`.
5. Fill in `car.json` and add the car to the table above.

The full walkthrough is in [`cars/README.md`](cars/README.md).

## Tools

- **SketchMonkey** for concepts and colour, material, and finish direction. The lower cladding, floating bumpers and chin vents were picked from its concept sketches, and the cyberpunk look of seven cars, the body details and the newer add-ons started from its concept renders.
- **[3DJ](https://www.3dj.app) CAD** for the body shells of all sixteen vehicles (B-Rep solids; the first eleven also have STEP exports), and Python with `manifold3d` in [`shared/garage.py`](shared/garage.py) for the wheel and axle system and the windows, lamps and light bars.
- **Turntable** for 3D viewing and renders.
- **Print confirm** for the print check on every car, or `scripts/print_check.py` for the same evidence pack from the repo.

## Safety

These are hobby prints, not certified toys. The design rules aim for kid-safe parts, but nothing here has been tested against EN 71, ASTM F963, or any other toy safety standard. Print quality varies between printers and materials, so inspect every print before handing it to a child, and check it again from time to time.

**Not for children under three.** The cars are the size of common die-cast cars. A wheelset that is pulled out of its snap, and every roof add-on, fits the small parts cylinder that toy standards use for choking hazards. The snap is calculated to hold against a straight pull of 19 to 40 N in PLA, and a pull on one wheel takes less, so a determined child can get a wheelset out. Where that matters, glue the wheelsets in as described in [`shared/`](shared/) and leave the add-ons off.

## License

- **Car designs** (everything in `cars/`, `shared/`, and `docs/`) are licensed under [CC BY-NC-SA 4.0](LICENSES/CC-BY-NC-SA-4.0.txt). Print them, share them, and remix them with credit. Selling prints or files needs permission.
- **Code** (`app/` and `scripts/`) is licensed under [MIT](LICENSES/MIT.txt).

The details are in [`LICENSE`](LICENSE).
