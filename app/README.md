# Showcase app

The home of the collection's showcase: a gallery of every car with a 3D viewer, specs, print settings, and downloads.

Nothing has been added yet. The showcase starts life as a single self-contained page, and its source will move in here so it can grow into its own app.

## How it connects to the cars

- Each car describes itself in `cars/<car-name>/car.json`. The app reads those files instead of keeping its own list.
- Meshes come from `cars/<car-name>/exports/` and images from `cars/<car-name>/renders/`.
- A car only appears as ready to print once its `status` is `print-checked` or `printed`.

## License

Code in this folder is MIT licensed. See [`../LICENSES/MIT.txt`](../LICENSES/MIT.txt). The car designs it displays keep their own license, CC BY-NC-SA 4.0.
