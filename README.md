# Trac Optics Goggle Viewer

A 3D interactive viewer for the Trac Optics goggle assembly. Built with Three.js — fully self-contained, no internet required.

## Quick Start

1. Make sure all files are in the same folder (see **Files** below)
2. Double-click `index.html` to open in your browser
   - **OR** run `python3 server.py` and open `http://localhost:8000/index.html`
3. Done!

> **Note:** If the model doesn't load when opening `index.html` directly, use the `server.py` method (some browsers block 3D models loaded directly from disk for security reasons).

## Controls

| Action | How |
|--------|-----|
| **Rotate** | Click & drag |
| **Zoom** | Scroll wheel |
| **Pan** | Right-click & drag |

## Main Buttons (bottom bar)

| Button | What it does |
|--------|-------------|
| **Explode** | Separates all goggle parts into an exploded view. Click again to reassemble. |
| **Labels** | Toggles part name badges on each component. |
| **Pause / Play** | Pauses or resumes automatic rotation. |
| **Reset View** | Returns camera to default position, collapses explode, zeroes any adjustments. |

## Developer Panel

Press **D** (or add `?dev=true` to the URL) to open the developer panel.

Inside the dev panel:

### Per-Part Sliders
Each goggle component has **Dir X**, **Dir Y**, **Dir Z**, and **Explode Distance** sliders to control how it separates in the exploded view.

### Labels Folder
- **Edit Part Label** — prompts for a part ID and new label text
- **Clear All Labels** — removes all custom labels

### Actions Folder
- **Rotation Speed** — slider (0–5) controlling auto-rotation speed
- **Reset All** — resets all per-part explode directions and distances to defaults
- **Export Config** — downloads current settings as a JSON file

### Camera & Lighting Folder
- **Camera** — X/Y/Z position sliders for the camera
- **Target** — X/Y/Z position sliders for the camera focus point
- **Lighting** — intensity and X/Y/Z position sliders for all lights
- **Reset Camera** — resets camera and target to defaults
- **Reset Lighting Default** — resets all lighting to defaults

All camera and lighting settings persist automatically between sessions (saved in your browser).

### Label Editing
- **Edit Part Label** — click, type a new name, press OK
- Labels persist via your browser's local storage

## Dragging Labels

Labels can be repositioned by click-dragging them directly on the viewer. They stay where you put them.

## Files

| File | Purpose |
|------|---------|
| `index.html` | Main viewer application |
| `trac_optics_source.glb` | 3D model file |
| `three.min.js` | Three.js 3D library |
| `OrbitControls.js` | Mouse camera controls |
| `GLTFLoader.js` | GLB model loader |
| `lil-gui.umd.min.js` | Developer panel UI |
| `server.py` | Simple local web server |

## Sharing

To send this to someone:
- Zip the entire folder and send it
- They just unzip and open `index.html` in their browser
- Everything runs locally — no server needed (though `server.py` is included for convenience)

## Troubleshooting

- **Model doesn't load?** Use `python3 server.py` instead of opening `index.html` directly
- **Labels not showing?** Click "Labels" button on the main bar, or toggle the "Labels" button again
- **Deviator panel not opening?** Press **D** or add `?dev=true` to the URL
- **Settings not persisting?** Check that your browser allows local storage for the page
