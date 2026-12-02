#!/usr/bin/env python3
"""Build the README animations (animated WebP) from tools/readme-media.py shots.

    python3 tools/make-animations.py SHOTS_DIR [hero|session|prettify|tour ...]

  hero      stock.png → kpp.png, an eased wipe            → assets/hero.webp
  session   session-*.png: write a note, close, reopen    → assets/session.webp
  prettify  prettify-before.png → prettify-after.png      → assets/prettify.webp
  tour      theme-<source>.png for every theme in TOUR    → assets/theme-tour.webp
  stills    languages.png (captioned, its own proportions) → assets/languages.webp

Every frame gets the same caption pill: measured to its text, anti-aliased, in one place.
Holds are single long frames, transitions run at 30 fps with an ease-in-out curve, and the
result is a full-colour animated WebP (no GIF palette banding). Needs Pillow and the Rubik font.
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT_W, OUT_H = 1320, 840          # shown at ~880 px wide on GitHub: 1.5× for sharp text
FPS_MS = 33                       # transition frame time (~30 fps)
FONT_FAMILY = "Rubik"               # Caelestia's UI font: friendly but clean

TOUR = [("caelestia", "Caelestia · follows your wallpaper", "#f2b8c6"),
        ("rose-pine", "Rosé Pine", "#ebbcba"), ("kanagawa-wave", "Kanagawa", "#7e9cd8"),
        ("everforest-dark", "Everforest", "#a7c080"), ("night-owl", "Night Owl", "#82aaff"),
        ("synthwave-84", "Synthwave '84", "#ff7edb"), ("light", "Kate++ Light", "#8b6cff")]
ACCENT = "#8b6cff"                # Kate++ purple (README badges, icon)


def ease(t: float) -> float:
    return 0.5 - 0.5 * math.cos(math.pi * t)


def load(path: Path) -> Image.Image:
    img = Image.open(path).convert("RGB")
    if img.size != (OUT_W, OUT_H):
        # shots are 16:10; crop any other ratio from the top-left (menus and tabs stay)
        ratio = OUT_W / OUT_H
        w, h = img.size
        if w / h > ratio:
            img = img.crop((0, 0, round(h * ratio), h))
        elif w / h < ratio:
            img = img.crop((0, 0, w, round(w / ratio)))
        img = img.resize((OUT_W, OUT_H), Image.LANCZOS)
    return img


def _font(size: int) -> ImageFont.FreeTypeFont:
    path = subprocess.run(["fc-match", "-f", "%{file}", FONT_FAMILY], capture_output=True,
                          text=True).stdout
    if FONT_FAMILY.lower() not in Path(path).name.lower():
        sys.exit(f"the {FONT_FAMILY} font isn't installed (Arch: pacman -S ttf-rubik)")
    font = ImageFont.truetype(path, size)
    try:
        font.set_variation_by_axes([560])   # between Medium and SemiBold
    except (OSError, AttributeError):
        pass
    return font


def pill(text: str, accent: str = ACCENT, scale: int = 3, grow: float = 1.0) -> Image.Image:
    """A caption pill sized to its text: dark glass, hairline border, a coloured dot.
    Drawn at `scale`× and reduced, so edges and text are smooth."""
    size = round(OUT_W * 0.0175 * grow) * scale
    font = _font(size)
    tw = round(font.getlength(text))
    _, top, _, bottom = font.getbbox("Hgjy")        # one height for every caption
    th = bottom - top
    pad_x, pad_y = round(size * 0.85), round(size * 0.55)
    dot = round(size * 0.42)
    gap = round(size * 0.5)
    w = pad_x * 2 + dot + gap + tw
    h = max(th, dot) + pad_y * 2
    shadow = round(size * 0.6)
    img = Image.new("RGBA", (w + shadow * 2, h + shadow * 2), (0, 0, 0, 0))
    # soft shadow
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((shadow, shadow + scale * 2, shadow + w, shadow + h + scale * 2),
                                         radius=h // 2, fill=(0, 0, 0, 110))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(shadow / 2)))
    d = ImageDraw.Draw(img)
    box = (shadow, shadow, shadow + w, shadow + h)
    d.rounded_rectangle(box, radius=h // 2, fill=(14, 16, 22, 214),
                        outline=(255, 255, 255, 40), width=max(1, scale))
    cy = shadow + h / 2
    x = shadow + pad_x
    d.ellipse((x, cy - dot / 2, x + dot, cy + dot / 2), fill=accent)
    d.text((x + dot + gap, cy), text, font=font, fill=(240, 243, 246, 255), anchor="lm")
    return img.resize((img.width // scale, img.height // scale), Image.LANCZOS)


def captioned(img: Image.Image, text: str, accent: str = ACCENT, side: str = "right") -> Image.Image:
    p = pill(text, accent)
    margin = round(OUT_W * 0.022)
    x = img.width - margin - p.width if side == "right" else margin
    y = img.height - margin - p.height
    out = img.convert("RGBA")
    out.alpha_composite(p, (max(0, x), y))
    return out.convert("RGB")


def closed(img: Image.Image) -> Image.Image:
    """Kate is gone: the last frame blurred and dimmed, with a centred card."""
    bg = img.filter(ImageFilter.GaussianBlur(14))
    bg = Image.blend(bg, Image.new("RGB", bg.size, (8, 9, 12)), 0.55).convert("RGBA")
    card = pill("Kate closed · nothing asked, nothing lost", "#ffb4ab", grow=1.45)
    bg.alpha_composite(card, ((OUT_W - card.width) // 2, (OUT_H - card.height) // 2))
    return bg.convert("RGB")


def fade(a: Image.Image, b: Image.Image, ms: int = 600):
    n = max(2, ms // FPS_MS)
    return [(Image.blend(a, b, ease(k / n)), FPS_MS) for k in range(1, n)]


def wipe(a: Image.Image, b: Image.Image, ms: int = 1100, leftward: bool = True):
    """Reveal b over a with a moving divider (a bright line with a soft glow)."""
    n = max(2, ms // FPS_MS)
    frames = []
    for k in range(1, n):
        e = ease(k / n)
        x = round(OUT_W * (1 - e)) if leftward else round(OUT_W * e)
        f = a.copy() if leftward else b.copy()
        top = b if leftward else a
        f.paste(top.crop((x, 0, OUT_W, OUT_H)), (x, 0))
        glow = Image.new("RGBA", (OUT_W, OUT_H), (0, 0, 0, 0))
        g = ImageDraw.Draw(glow)
        g.rectangle((x - 6, 0, x + 6, OUT_H), fill=(139, 108, 255, 90))
        glow = glow.filter(ImageFilter.GaussianBlur(8))
        g = ImageDraw.Draw(glow)
        g.rectangle((x - 1, 0, x + 1, OUT_H), fill=(255, 255, 255, 235))
        out = f.convert("RGBA")
        out.alpha_composite(glow)
        frames.append((out.convert("RGB"), FPS_MS))
    return frames


_MASKS: dict = {}


def rounded(img: Image.Image) -> Image.Image:
    """Round the corners (transparent), so every picture reads as one card on GitHub's dark
    and light page alike."""
    if img.size not in _MASKS:
        w, h = img.size
        r, s = round(OUT_W * 0.012), 4
        big = Image.new("L", (w * s, h * s), 0)
        ImageDraw.Draw(big).rounded_rectangle((0, 0, w * s - 1, h * s - 1), radius=r * s, fill=255)
        _MASKS[img.size] = big.resize((w, h), Image.LANCZOS)
    out = img.convert("RGBA")
    out.putalpha(_MASKS[img.size])
    return out


def sweep(a: Image.Image, b: Image.Image, ms: int = 900):
    """b glides in from the right behind a feathered edge. Unlike a crossfade, each frame
    changes only a narrow strip, so the WebP stays small."""
    n = max(2, ms // FPS_MS)
    feather = round(OUT_W * 0.09)
    ramp = Image.linear_gradient("L").rotate(90, expand=True).resize((feather, OUT_H))  # 0 → 255
    frames = []
    for k in range(1, n):
        x = round((OUT_W + feather) * (1 - ease(k / n))) - feather   # left edge of the ramp
        mask = Image.new("L", (OUT_W, OUT_H), 0)
        mask.paste(255, (max(0, x + feather), 0, OUT_W, OUT_H))
        mask.paste(ramp, (x, 0))   # old picture fades into the new one across the edge
        frames.append((Image.composite(b, a, mask), FPS_MS))
    return frames


ENCODE = dict(quality=78, method=6, kmin=1, kmax=60, allow_mixed=True, minimize_size=True)


def save(frames, name: str):
    out = ROOT / "assets" / name
    imgs = [rounded(f) for f, _ in frames]
    if len(imgs) == 1:
        imgs[0].save(out, quality=88, method=6)
        print(f"wrote {out} ({out.stat().st_size // 1024} KB)")
        return
    imgs[0].save(out, save_all=True, append_images=imgs[1:], duration=[d for _, d in frames],
                 loop=0, lossless=False, **ENCODE)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB, {len(frames)} frames)")


def hero(shots: Path):
    before = captioned(load(shots / "stock.png"), "Stock Kate", "#9aa4b2", side="left")
    after = captioned(load(shots / "kpp.png"), "Kate++", ACCENT)
    # opens on Kate++ (the still people see first), then shows where it came from
    save([(after, 2600), *wipe(after, before, leftward=False), (before, 1700), *wipe(before, after)],
         "hero.webp")


def session(shots: Path):
    """session-type-NNN.png (typing, one frame per key) and session-reopened.png"""
    typing = sorted(shots.glob("session-type-*.png"))
    frames = []
    caption = "Write a quick note"
    for i, p in enumerate(typing):
        frames.append((captioned(load(p), caption), 1400 if i == 0 else 70))
    last = frames[-1][0]
    frames[-1] = (last, 1300)
    gone = closed(load(typing[-1]))
    reopened = captioned(load(shots / "session-reopened.png"), "Open it again · still there", "#a7c080")
    frames += [*fade(last, gone, 450), (gone, 1700), *fade(gone, reopened, 450), (reopened, 2600),
               *fade(reopened, frames[0][0], 500)]
    save(frames, "session.webp")


def prettify(shots: Path):
    before = captioned(load(shots / "prettify-before.png"), "One long line of JSON", "#ffb4ab")
    after = captioned(load(shots / "prettify-after.png"), "Prettify · one click", "#a7c080")
    save([(before, 1800), *fade(before, after, 500), (after, 2600), *fade(after, before, 500)],
         "prettify.webp")


def tour(shots: Path):
    cards = [captioned(load(shots / f"theme-{src}.png"), label, accent) for src, label, accent in TOUR]
    frames = []
    for i, c in enumerate(cards):
        frames += [(c, 1800), *sweep(c, cards[(i + 1) % len(cards)])]
    save(frames, "theme-tour.webp")


STILLS = [("languages", "Alt+N · hover a letter, pick a language", "#7e9cd8")]


def stills(shots: Path):
    """Screenshots keep their own proportions (the Language menu shot is taller)."""
    for name, caption, accent in STILLS:
        img = Image.open(shots / f"{name}.png").convert("RGB")
        img = img.resize((OUT_W, round(img.height * OUT_W / img.width)), Image.LANCZOS)
        save([(captioned(img, caption, accent), 0)], f"{name}.webp")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    shots = Path(sys.argv[1])
    todo = sys.argv[2:] or ["hero", "session", "prettify", "tour", "stills"]
    for name in todo:
        {"hero": hero, "session": session, "prettify": prettify, "tour": tour, "stills": stills}[name](shots)


if __name__ == "__main__":
    main()
