---
name: cinematic-history-diorama
description: Generate 2:1 (1920x960) 24fps Three.js 3D miniature diorama scenes with articulated chiaroscuro 2D character puppets, Johnny Harris transitions, and deterministic Playwright/FFmpeg video rendering for Kdenlive documentaries.
---

# Cinematic History Diorama Skill

Use this skill when creating animated historical documentary scenes (e.g., Napoleon Bonaparte, geopolitical explainers, Johnny Harris-style 2.5D/3D dioramas) in HTML, JavaScript, and Three.js (`three@0.147.0`).

## Core Pipeline
1. **Read Design & Token Rules:** Load `brand-tokens.json` and `references/BRAND_DESIGN_SYSTEM.md` before writing code.
2. **Script Breakdown:** Break the narration into `2.4s–4.4s` visual beats matching emotional shifts (isolation, tension, majesty, crisis, collapse). Keep on-screen text strictly minimal (era markers, map/dossier labels) with **zero narration captions**.
3. **Build 3D Diorama + Articulated 2D Puppets:**
   - Pre-bake procedural `CanvasTexture`s at startup (damask walls, cobbles, wood, distinct oil paintings, chalkboards, maps, sedimentary strata).
   - Apply `shadow.bias = -0.0008` and `shadow.normalBias = 0.05` on all shadow-casting lights.
   - Use circular radial bokeh sprites for dust/embers (`PointsMaterial.map`), never raw square points.
   - Use `1:7.5` realistic human proportions, flush collars, chiseled faces, and saccade eyeball animation (`12 fps` stepped motion).
4. **Deterministic Render Contract:**
   - Drive every frame via `renderAt(t)` and expose `window.seekTo(seconds)`.
   - Honor `?render=1` to hide `#dock` and `#prog` for exact `1920×960` capture.
5. **Render to MP4 for Kdenlive:**
   Run `python scripts/render.py <scene.html> <duration_sec> <output.mp4>`.