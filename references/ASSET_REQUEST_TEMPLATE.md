# Episode Asset Checklist — `<episode-slug>`

## A. Required Production Assets (Cannot Be Replaced by Code)
- [ ] **Urdu Voiceover (`assets/audio/vo/<episode>.mp3`)** — Clean studio narration with beat timestamps noted.
- [ ] **Host Green-Screen A-Roll (`assets/a-roll/raw/<clip>.mp4`)** — Filmed for left/right-third chroma-key compositing (if host appears on camera).
- [ ] **Documentary Music Bed (`assets/audio/music/<track>.mp3`)** — Ambient tension / orchestral underscore (ducked `-20 dB` under VO).

## B. Optional Visual Upgrades (Procedural 3D + Articulated Rig Works Without These)
If authentic archival photos or real cutouts are available, drop them into the paths below to auto-upgrade the procedural slots:
- [ ] `assets/characters/<character-id>_head.png` — Transparent PNG head cutout (mounted onto the articulated 2D puppet body).
- [ ] `assets/b-roll/<scene-id>.jpg` or `.mp4` — Authentic historical paintings, maps, or archival clips for `4:3 CRT` / framed wall inserts.
- [ ] `assets/audio/sfx/<bucket>/<sound>.wav` — Tactile SFX (`paper-rustle`, `marker-sweep`, `shutter-click`, `riser-hit`, `whoosh`).

---

### Guardrails
- **Do NOT generate:** Stick-figure bobbleheads, cartoon smiley faces, floating narration captions, or flat untextured geometric placeholders.
- **Do generate procedurally:** 3D Three.js miniature dioramas, textured historical rooms/terrains, volumetric lighting, and `1:7.5` chiaroscuro articulated character puppets.