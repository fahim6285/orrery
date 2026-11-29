# Earth Atlas

An interactive 3D globe of the Earth with real imagery, borders, rivers, railways, highways, airports, cities and live day and night.

![Earth Atlas preview](docs/preview.png)

Free and open source (MIT). Made by [Fahimuddin Shaik](https://github.com/fahim6285) and dedicated to students, teachers and curious minds everywhere.

## What you can do

- Real satellite imagery with terrain relief, clouds and live day and night lighting.
- Switchable map layers: countries, states and provinces, rivers and lakes, railways, major highways, India districts, airports, and cities and towns.
- Search for a city, district or airport and fly to it.
- Click anywhere on the globe to read its latitude and longitude and the nearest named places.
- Works with mouse, touch and keyboard.

## Run it on your computer

You need a modern browser (Chrome, Edge, Firefox or Safari) and about 9 MB of disk space. Pick whichever option is easiest for you.

**Option 1: one click (needs Python 3, which most computers already have)**

1. Click the green **Code** button on GitHub, then **Download ZIP**, and unzip it.
2. Windows: double-click `start.bat`. macOS or Linux: run `./start.sh` in a terminal (or `python3 run.py`).
3. Your browser opens the app at `http://localhost:8000`. Press Ctrl+C in the terminal to stop.

**Option 2: any static web server**

From inside this folder run one of these, then open the address it prints:

```
python -m http.server 8000
npx serve
```

**Option 3: host it for free on GitHub Pages**

Fork this repository, open **Settings > Pages**, choose the `main` branch and the root folder, and save. Your copy goes live at `https://<your-username>.github.io/earth-atlas/`.

**Why not just double-click `index.html`?** Browsers block local image and data files opened straight from disk, so the scene would load blank. A local server (any option above) fixes this. Nothing is installed and nothing is sent anywhere.

## Controls

- Drag to rotate, scroll or pinch to zoom.
- Click the globe to read coordinates and nearby places.
- H hides the interface.

## What is inside

```
index.html      the whole app (HTML, CSS and JavaScript in one file)
lib/            three.js r128 (MIT), bundled so the app works offline
tex/            textures, map layers and place data
run.py          tiny local server that opens the app for you
start.bat       double-click launcher for Windows
start.sh        launcher for macOS and Linux
docs/           preview image
```

Everything needed, including three.js, is in this folder, so it runs fully offline.

## Customise it

Everything lives in `index.html`, so you can open it in any text editor. Colours are CSS variables near the top of the file. Fork it, change it and share it.

## Data and credits

- 3D engine: [three.js](https://threejs.org) (MIT licence), bundled in `lib/`.
- Imagery, map layers and place data in `tex/` come from public datasets (NASA imagery and Natural Earth style boundary data, as noted in the source comments). Please check each upstream dataset's own terms before redistributing the files separately from this project.
- Figures shown in the app are rounded for exploring and teaching. For research or navigation, use primary sources such as the NASA Exoplanet Archive.

## Licence

MIT, see [LICENSE](LICENSE). Use it, learn from it and build on it. A link back is appreciated but not required.

## Contributing

Bug reports, ideas and pull requests are welcome. Please open an issue first for big changes.
