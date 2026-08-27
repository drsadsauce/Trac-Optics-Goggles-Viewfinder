# Trac Optics Goggle Viewer — Project Handoff

**Date:** 2026-08-26
**Current Version:** index.html (59,275 bytes, single-file viewer)
**Server:** `python3 server.py` or `python3 -m http.server 8006` — http://localhost:8006
**GLB:** `trac_optics_source.glb` — 17,625,512 bytes, ~294K vertices, ~366K triangles

**Latest changes (2026-08-26):** Background lightened to `#1a1a1a` (was `#0a0a0a`/`0x0f0f0f`). Click card now shows only part name (was showing ID, vertices, triangles, material, explode state).

---

## File Structure

```
Trac Optics Goggle Viewer/
├── index.html              ← Single-file viewer (59,275 bytes)
├── trac_optics_source.glb  ← Source model (17,625,512 bytes)
├── three.min.js            ← Three.js r128 (local)
├── OrbitControls.js        ← OrbitControls plugin (local)
├── GLTFLoader.js           ← GLTFLoader plugin (local)
├── lil-gui.umd.min.js      ← Dev panel UI (local, 28,277 bytes)
├── server.py               ← Simple HTTP server
├── server_nocache.py       ← HTTP server with no-cache headers
├── README.md               ← Setup instructions
├── MEASURED.txt            ← GLB measurements
├── HANDOFF.md              ← This file
└── web_viewer_build/
    └── references/
        └── position-based-explode.md
```

---

## Current State

Built on git baseline `7f33496` (initial state). All changes applied inline to `index.html`. No external dependencies — fully self-contained for embedding/CSP compliance.

---

## What's Working

### Asset Loading & Scene
- ✅ GLB loads via GLTFLoader, 8 meshes classified into 8 part groups
- ✅ Scene background: `0x1a1a1a` (updated 2026-08-26, was `0x0f0f0f`)
- ✅ CSS body + loading overlay: `#1a1a1a` (same update)
- ✅ ACES tone mapping, exposure 0.8
- ✅ Camera: near=0.1, far=2000, FOV=45, position `(0, 0, 1.5)`
- ✅ 7 scene lights: ambient, hemi, key, fill, rim, bounce, point
- ✅ All lights exposed as module-level variables for dev panel control

### Explode View
- ✅ Position-based explode directions (no hardcoded vectors):
  ```js
  dir.x = origPos.x >= 0 ? 1.0 : -1.0;
  dir.y = 0.4;
  dir.z = origPos.z >= 0 ? -0.1 : 0.1;
  ```
- ✅ Independent part movement (strap hooks + triglides each move independently, not grouped)
- ✅ Smooth cubic interpolation, frame-rate independent (600ms animation)
- ✅ Explode distances: goggle_body 25, nose_bridge 35, strap_hooks 50, buckles 85, temples 50
- ✅ Reset View: collapses explode animation, resets all part positions, recalculates camera

### Labels
- ✅ Labels toggle on/off (button or `L` key)
- ✅ Labels track 3D world position projected to screen coords
- ✅ Hidden drag-and-drop (no UI control — just grab labels and move them)
- ✅ Custom label names via dev panel "Labels" folder
- ✅ All label data persists to localStorage

### Click Interaction
- ✅ Click a part → popup card in top-right corner shows only the **part name**
- ✅ Part name from `pm.part.name` (e.g. "Main Goggle Body / Visor")
- ✅ Click empty space or Escape → deselect, hide card
- ✅ Selected part highlights with emissive glow

### Dev Panel (lil-gui)
- ✅ Hidden by default, toggle with `D` key or `?dev=true` URL param
- ✅ Per-part Dir X/Y/Z sliders (adjust explode direction per part)
- ✅ Per-part explode distance slider
- ✅ Labels folder: "Edit Part Label" (prompts for part ID + new name), "Clear All Labels"
- ✅ Camera & Lighting folder:
  - Camera Position X/Y/Z
  - Camera Target X/Y/Z
  - Lighting: intensity + position X/Y/Z for all 7 lights
  - "Reset Camera" button (camera back to `(0, 0, 1.5)`, target to `(0, 0.02, 0)`)
  - "Reset Lighting Default" button
- ✅ Camera/lighting settings persist to localStorage key `trac_optics_cam_light_settings`
- ✅ Labels data persists to localStorage key `trac_optics_label_settings`

### Global Rotation
- ✅ Pause/Play button (button or `P` key)
- ✅ Speed slider (0–5) in dev panel Actions folder
- ✅ Speed persists to localStorage

### Keyboard Shortcuts
- `Space` — toggle explode
- `L` — toggle labels
- `D` — toggle dev panel
- `P` — toggle pause/resume
- `R` — reset camera/view
- `Escape` — deselect part

### UI
- ✅ Controls bar (bottom center): Explode | Labels | Pause | Reset View
- ✅ Title bar: "Trac Optics" (plain text, no pill styling)
- ✅ Part info card: top-right, shows part name only (updated 2026-08-26)
- ✅ Status bar: hidden (`display: none`)

---

## Known Issues & Quirks

### GLB Mesh Naming (LEFT/RIGHT SWAP)
The GLB model has `buckle_left` mesh at X=+49.22 (physically on the right side) and `buckle_right` at X=-49.22 (physically on the left). This was compensated in `classifyByName`:
- Mesh named `buckle_right` → classified as PART ID `buckle_left`
- Mesh named `buckle_left` → classified as PART ID `buckle_right`

This swap is intentional and correct. The PARTS array reflects the swapped IDs.

### Part Color Definitions in PARTS Array
Some PARTS entries have `color: 0x0a0a0a` — these are **material color definitions**, not background colors. Do NOT change these; they are separate from the scene/CSS background (which is now `#1a1a1a`).

### lil-gui Folder Persistence
lil-gui folders auto-persist collapsed state to localStorage. If dev panel behaves oddly, try clearing localStorage:
```js
// In browser console:
localStorage.removeItem('trac_optics_cam_light_settings');
localStorage.removeItem('trac_optics_label_settings');
```

### Auto-Rotate Pivot
The orbit controls target is dynamically calculated after model load based on the final scene bounding box center. If pivot shifts unexpectedly, check that `controls.target.set(...)` is called in the post-reparent section of `onModelLoaded`.

---

## Quick Commands

```bash
# Start server
cd "/home/igsol/Desktop/Trac Optics Goggle Viewer"
python3 server.py

# Or: python3 -m http.server 8006
# Then: http://localhost:8006

# Kill server
kill $(lsof -t -i :8000)  # or whichever port

# Verify GLB served
curl -sI http://127.0.0.1:8006/trac_optics_source.glb | grep content-length

# Clear all localStorage data
# (Open browser console at http://localhost:8006 and run:)
localStorage.clear();

# Rebuild zip
cd "/home/igsol/Desktop/Trac Optics Goggle Viewer"
zip -r ~/Desktop/Trac_Optics_Goggle_Viewer.zip index.html trac_optics_source.glb three.min.js OrbitControls.js GLTFLoader.js lil-gui.umd.min.js server.py README.md
```

---

## Change Log

| Date | Change |
|------|--------|
| 2026-08-26 | Background lightened: CSS body/overlay `#0a0a0a`→`#1a1a1a`, scene `0x0f0f0f`→`0x1a1a1a` |
| 2026-08-26 | Click card simplified: shows **only part name**, removed Part ID/Vertices/Triangles/Material/Explode |
| 2026-08-26 | Auto-rotate pivot fixed: dynamic `controls.target` computed from final scene bounding box after reparenting |
| 2026-08-26 | Actions folder Speed slider fixed: lil-gui binding `'value'`→`'autoRotateSpeed'` |
| 2026-08-26 | Click-interaction popup card implemented: raycasting, emissive highlight, name-only display |
| 2026-08-26 | Hidden drag-and-drop for labels: `mousedown/mousemove/mouseup` on label DOM, no UI controls |
| 2026-08-26 | Label editing restored to dev panel "Labels" folder (Edit/Clear buttons) |
| 2026-08-26 | Camera & Lighting dev panel: all 7 lights + camera position/target exposed as sliders |
| 2026-08-26 | Camera/lighting persistence via `localStorage` (`trac_optics_cam_light_settings`) |
| 2026-08-26 | Title bar pill styling removed → plain "Trac Optics" text |
| 2026-08-26 | Status pill hidden (`display: none`) |
| 2026-08-26 | Label leader lines/arrows/SVG completely removed |
| 2026-08-26 | Global rotation controls: Pause/Play button, Speed slider (0–5), 'P' key shortcut |
| 2026-08-26 | Reset View enhanced: collapses explode, resets rotations, recalculates camera |
| 2026-08-26 | `fitCameraToModel` fixed: `expandByObject` instead of overwrite loop |
| 2026-08-26 | Camera clipping fixed: removed `near=0.001`/`far=500` overrides in `fitCameraToModel` |
| 2026-08-26 | Controls bar cleaned to exactly 4 buttons |
| 2026-08-25 | lil-gui switched from jsDelivr CDN to local file (`lil-gui.umd.min.js`) for embedding |
| 2026-08-25 | Per-part rotation sliders removed, global pause/rotation retained |
| 2026-08-25 | Labels folder restored to dev panel |
| 2026-08-25 | Independent part movement (strap hooks/triglides no longer grouped) |
| 2026-08-25 | Position-based explode direction derivation replaces hardcoded vectors |
| 2026-08-25 | Buckle mesh name swap in `classifyByName` to compensate for GLB geometry |
| 2026-08-25 | lil-gui dev panel integrated with per-part sliders, label editing, export config |
| 2026-08-24 | Label drag-to-reposition with localStorage persistence |
| 2026-08-24 | Initial git baseline |

---

## Embedding

Viewer is fully embeddable — zero external dependencies. All scripts are local. CSP-compliant (no `eval()`, no inline `eval()`-style code). Ready for `<iframe>` embedding or direct HTML inclusion.
