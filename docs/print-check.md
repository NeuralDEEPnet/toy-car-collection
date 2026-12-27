# Print check

Every car goes through this check before it is called done. It has two halves: a digital check on the files, and a physical check on a real print.

## Status ladder

| Status | Meaning |
| --- | --- |
| `concept` | The look is settled, nothing is modelled |
| `modelled` | Parametric source exists and exports build |
| `print-checked` | The digital check below passes and the evidence is saved |
| `printed` | A real print passed the physical check |

## Digital check

Run on the exported files, one part at a time.

| Gate | Passes when |
| --- | --- |
| Closed mesh | The mesh is watertight and manifold, with no holes, flipped faces, or stray shells |
| Size | The part fits the build volume and matches the dimensions in `car.json` |
| Wall thickness | No wall is thinner than the minimum in [`design-rules.md`](design-rules.md) |
| Overhangs | Nothing needs supports in the exported orientation |
| Moving clearances | The gaps around wheels and axles match the values in [`../shared/`](../shared/), and each wheelset sits in its bearing with no interference |
| Edges | No sharp outside edges or points |
| Small parts | No wheel can come off its axle, and the car itself is too big for the small parts cylinder. The build records whether a wheelset that is pulled out of its snap fits the cylinder. Where it does, as on every car at die-cast size, the car's page and `car.json` carry the age guidance from [`design-rules.md`](design-rules.md) |
| Exports | STL and 3MF are present, named correctly, and listed in `car.json` |

The wall gate measures 40,000 points spread over the surface of each part. It passes when less than 0.5% of them sit on a wall under 0.8 mm. Fewer points made the reading jump by about a tenth of a point from one run to the next, which matters on a car that is close to the limit.

The verdict is `pass`, `review`, or `fail`.

- **pass** means every gate passes.
- **review** means a gate needs a human look, such as a thin area that might be fine. Say which, and why.
- **fail** means the model goes back to be fixed.

Save the evidence in `cars/<car-name>/print-check/`, then record the verdict and date in `car.json`. The evidence is the report from the check tool, as `evidence.json`, plus any heat-map or section images that explain a `review`.

A digital pass is a measurement of the geometry. It does not replace slicing the file and printing it.

## Physical check

Run on a real print, using the settings recorded for the car.

| Test | Passes when |
| --- | --- |
| Snap | Each wheelset clicks into the body under a firm push of an adult's thumbs, and the clip shows no white line or crack afterwards |
| Wheels free | All four wheels turn after a firm twist by hand, with no tools |
| Roll | The car rolls down a gentle ramp on its own and runs straight |
| Wheel pull | A firm pull and wiggle on each wheel does not remove the wheelset, and never breaks a wheel off its axle. If the wheelset comes out, tighten `SNAP` in `shared/` after a coupon print, or use the glue lock described there |
| Drop | The car survives several drops from table height onto a hard floor with nothing broken or loosened |
| Touch | Running a finger over every edge and corner finds nothing sharp |

Record the printer, material, and result under `physical_test` in `car.json`. Add a row to the clearance log and to the snap log in [`../shared/README.md`](../shared/README.md). Print the two coupons in [`../shared/test-prints/`](../shared/test-prints/) first: they answer both questions in under an hour of printing, a wheelset to try them with included.

## When something changes

- A change to a car's geometry sends that car back through the digital check.
- A change to anything in `shared/` sends every car that uses it back through the digital check.
- A change to a roof or an add-on goes through `scripts/addon_fit.py`, which sets every add-on on every car in CAD and reports any that touches more than the socket. `scripts/print_check.py --addons` checks the add-ons themselves.
