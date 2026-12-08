# Orrery

An interactive 3D model of the Solar System, nearby stars and the Milky Way, with moons, spacecraft and newly found exoplanets.

![Orrery preview](docs/preview.png)

![Saturn and its moons in Orrery](docs/saturn.jpg)

**Live demo: [fahim6285.github.io/orrery](https://fahim6285.github.io/orrery/)** (opens in any modern browser, nothing to install)

**Install it as an app:** open the live demo in Chrome, Edge or Safari and choose *Install app* (or *Add to Home Screen* on a phone). After the first visit it also works offline.

Free and open source (MIT). Made by [Fahimuddin Shaik](https://github.com/fahim6285) and dedicated to students, teachers and curious minds everywhere.

## What you can do

- The eight planets, the Sun, the asteroid belt and major moons (Moon, Phobos, Deimos, Io, Europa, Ganymede, Callisto, Titan and more) with real surface imagery.
- Time controls from paused to ten years per second, so you can watch orbits unfold.
- Solar System, Galaxy and Nearby stars views, plus Earth-like exoplanet worlds you can pick from the list.
- Earth with country borders and place names, a spacecraft layer, and a "What’s new" panel.
- Works with mouse, touch and keyboard.

## Run it on your computer

You need a modern browser (Chrome, Edge, Firefox or Safari) and about 11 MB of disk space. Pick whichever option is easiest for you.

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

Fork this repository, open **Settings > Pages**, choose the `main` branch and the root folder, and save. Your copy goes live at `https://<your-username>.github.io/orrery/`.

**Why not just double-click `index.html`?** Browsers block local image and data files opened straight from disk, so the scene would load blank. A local server (any option above) fixes this. Nothing is installed and nothing is sent anywhere.

## Controls

- Drag to rotate, scroll or pinch to zoom.
- Double-click empty space for the overview.
- Arrow keys step through bodies.
- H hides the interface, G opens the galaxy view, S shows nearby stars.

The "What’s new" panel is a fixed snapshot written on 30 November 2026 and does not update by itself. Edit the `NEWS` list in `index.html` to refresh it.
## What is inside

```
index.html      the whole app (HTML, CSS and JavaScript in one file)
manifest.webmanifest, sw.js, icons/   install and offline support (PWA)
lib/            three.js r128 (MIT), bundled so the app works offline
tex/            textures, map layers and place data
run.py          tiny local server that opens the app for you
start.bat       double-click launcher for Windows
start.sh        launcher for macOS and Linux
docs/           preview image
```

Everything needed, including three.js, is in this folder. The only optional online item is the Google Fonts stylesheet; without internet the app simply uses your system fonts.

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

## Disclaimer

This is an educational, non-commercial project. Code is MIT licensed; third-party textures and data keep their own licences. Please read [DISCLAIMER.md](DISCLAIMER.md).
