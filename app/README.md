# Showcase app

The home of the collection's showcase: a gallery of every car with a 3D viewer, specs, print settings, and downloads.

The showcase is a plain static page: `index.html`, `app.js`, and generated data. Pick a car, orbit it, recolour body, roof, trim, glass and hubs, explode the parts, take it for a drive, change print scale, and see sizes, print-check results and files.

| File | What it is |
| --- | --- |
| `index.html`, `app.js` | The page and viewer, three.js r128 from a CDN, no build step |
| `data.js` | Generated from each `cars/<name>/car.json` and its print-check evidence |
| `models/<car>.json` | Generated: every mesh of a car as base64 binary STL |
| `models/wheels/<car>-<face>.json` | Generated: the other wheel faces for each car, loaded only when someone picks one in the wheel picker |
| `models/addons.json` | Generated: the add-on parts, kept in their own pack and their own `window.ADDONS` list so they can be gated separately later |

Regenerate the data after changing a car:

```
python3 scripts/build.py
python3 shared/addons/addons.py
python3 scripts/two_colour.py
python3 scripts/build_app.py
```

Serve the folder with any static server, such as `python3 -m http.server` inside `app/`. The STL download buttons use a host capability and stay inactive on a plain server; the files are in `cars/<name>/exports/`.

## How it connects to the cars

- Each car describes itself in `cars/<car-name>/car.json`. The app reads those files instead of keeping its own list.
- Meshes come from `cars/<car-name>/exports/` and images from `cars/<car-name>/renders/`.
- A car only appears as ready to print once its `status` is `print-checked` or `printed`.

## License

Code in this folder is MIT licensed. See [`../LICENSES/MIT.txt`](../LICENSES/MIT.txt). The car designs it displays keep their own license, CC BY-NC-SA 4.0.
