# Cruel Histories site tools (not published: GitHub Pages skips folders starting with _)

Kept in the repo so they survive workspace resets (the old /home/claude scripts were lost on 22 Dec 2026).

- `build_page.py specs/epNN.json` — writes episodes/<slug>/index.html from a spec (run from repo root).
- `release.py specs/epNN.json` — release day: homepage "Latest episode", next "Coming Sunday" card, adds the episode card, rebuilds sitemap.xml.
- `mkpins.py pins.json OUTDIR` — 1000x1500 Pinterest pins (fonts in fonts/). Image paths in the json must be staged copies (device_stage_files puts them under /mnt/user-data/uploads/Cruel Histories/...).
- `specs/` — one JSON per episode (ep07, ep09 so far). New episode: copy a spec, change the fields, write the body HTML, add a "release" block.

Workflow: `git pull` → build/release → check → commit (with the Co-Authored-By / Claude-Session lines) → `git push`.
