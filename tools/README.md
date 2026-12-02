# tools/

Helpers for working on Kate++ itself. Nothing here is installed or needed to use Kate++.

| Script | What it does |
|---|---|
| `readme-media.py` | Shoots the README pictures with real Kate windows: a throw-away `$HOME` per scene with a fresh install, on an invisible headless Hyprland monitor at 1.5× scale. Hyprland only; a few scenes borrow keyboard focus for some seconds. |
| `make-animations.py` | Turns those shots into the README animations and stills (`assets/*.webp`): measured caption pills, eased 30 fps transitions, rounded corners. Needs Pillow and the Rubik font. |
| `make-gallery.py` | Renders the theme galleries (`assets/themes.png`, `intensity.png`, `popular.png`) from the theme engine. Needs `ksyntaxhighlighter6`, Firefox, ImageMagick and Pillow. |

Refreshing the README media:

```bash
python3 tools/readme-media.py /tmp/kpp-shots all
python3 tools/make-animations.py /tmp/kpp-shots
python3 tools/make-gallery.py
```
