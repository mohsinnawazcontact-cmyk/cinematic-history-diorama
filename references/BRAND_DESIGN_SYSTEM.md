# Brand & Cinematic Documentary System — Mohsin Nawaz (`@mohsinnawaztalks`)

## 1. Core Identity & Editorial Philosophy
- **Genre:** Serious Cinematic Historical Documentary (Johnny Harris 2.5D/3D Diorama style—never comedic cartoons).
- **Spoken Language:** **Urdu** voiceover.
- **On-Screen Language:** **English only**, used sparingly for era dates (`1779`, `1804`, `1821`), dossier seals (`I. 1793 · CORSICA`), maps, charts, and lower thirds.
- **Strict Zero-Caption Rule:** Never render narration subtitles, karaoke captions, or word-by-word popups on screen.
- **Composition:** `1920 × 960` (`2:1` widescreen cinema), `24 fps` deterministic render master (`60 fps` live browser preview, `12 fps` stepped character limb/cutout motion).

---

## 2. Visual Architecture: 3D Worlds + Articulated 2D Characters

### A. Three.js 3D Miniature Diorama Sets
Every scene is built inside a lit 3D Three.js environment (`three@0.147.0`) featuring:
- **Atmospheric Lighting & Fog:** `FogExp2`, low ambient hemisphere light (`0.35–0.65`) paired with strong motivated key lights (`SpotLight` / `DirectionalLight`) and flickering warm candle/lantern `PointLight`s.
- **Shadow Hygiene (Mandatory):** Always set `light.shadow.bias = -0.0008` and `light.shadow.normalBias = 0.05` on shadow-casting lights to prevent shadow-acne striping on 2D character sprites.
- **Zero Plastic / Polka-Dot Textures:** Use procedural `CanvasTexture`s with organic grain: aged damask wallpaper + wood wainscoting, cobblestone quays, veined marble, worn leather books with cream page edges, horizontal chalk eraser streaks, sedimentary strata, and distinct oil paintings (coastal horizons, antique maps, alpine vistas).
- **Living Ambience:** Every scene must include subtle life—circular radial-bokeh dust motes (`PointsMaterial` with `dustBokehTex`, never square default points), translucent volumetric light cones, flickering candle flames, drifting sea mist, swaying foliage, and subtle organic camera drift.

### B. Dynamic 2D Chiaroscuro Character Rig
Characters are `CanvasTexture` sprites inside the 3D world (`castShadow = true`, `receiveShadow = true`) using:
- **Realistic `1:7.5` Human Proportions:** Angular chiseled jawlines, natural neck/collar seams (collars wrap flush behind the jaw—never protruding wings), and period-accurate uniforms tailored to the character’s age and rank.
- **Natural Acting & Eyeball Animation:**
  - **Saccades:** Eye gaze darts quickly (`0.12s`–`0.2s`) and holds, rather than drifting robotically like a pendulum.
  - **Irregular Blinks:** Natural `0.16s` blinks at varied timestamps.
  - **2-Segment Articulated Arms:** Shoulder → elbow → forearm + hand casting soft internal shadows across the torso.
  - **Staggered Timing:** Multiple characters in a scene never move in identical synchronized sine waves.
- **Optional PNG Override:** Supports swapping in real photographic/painting head PNGs from `assets/characters/` without breaking body animation.

---

## 3. Johnny Harris Documentary Transitions & Film Polish
- **Forbidden:** Cheesy solid-color wipes, slide-show fades, unrequested film countdown leaders.
- **Approved Transitions (`0.28s`):**
  - `paperWipe`: Vertical tan paper-roll wipe (`#D4B872`) with crisp dark edge.
  - `slideLeft`: Horizontal split-screen diorama slide.
  - `lightLeak`: Warm amber/orange film-burn cross-dissolve.
  - `whipZoom`: Fast camera push-in (`easeInOut`) with optical blur (`blur(8px)`).
  - `cut`: Hard editorial cut on dramatic plot turns.
- **Analog Finish:** Subtle 24 fps film dust specks, rare vertical hairline scratches, and radial edge vignette.

---

## 4. Deterministic Rendering Standard (Kdenlive Ready)
Every scene composition HTML file must:
1. Run completely deterministically from a single `window.seekTo(seconds)` function (`Math.sin`/`lerp` math driven by `t`, zero un-seekable CSS animations).
2. Support `?render=1` URL parameter to hide editor controls and render pure `1920×960` pixels.
3. Be practical on mid-range integrated GPUs (Intel Iris Xe / 16 GB RAM)—pre-bake static procedural textures once at startup.