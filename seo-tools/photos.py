# -*- coding: utf-8 -*-
"""Photo pipeline for the 2026-12 rebuild.

One place that turns an original photo into the fixed-ratio, multi-size derivatives the templates use,
and returns the <picture> markup. Derivatives are written once (skipped when they already exist) to
photos/d/<ratio>/<name>-<width>.<ext>.

Ratios (REBUILD brief, phase 7): hero 16:9, card 3:2, gallery 4:3, portrait 4:5, square 1:1, thumb 3:2 (144px).
Widths never exceed the original, so nothing is upscaled. The originals in this repo top out at 1920px,
which is why no 2400 or 2880 derivative exists yet (see REBUILD-NOTES.md, phase 7).
"""
import html as H
import re
from pathlib import Path

REPO = Path(__file__).parent.parent
OUT = "photos/d"
RATIOS = {"hero": (16, 9), "card": (3, 2), "gallery": (4, 3), "portrait": (4, 5), "square": (1, 1), "band": (21, 9)}
WIDTHS = {"hero": (800, 1200, 1600, 1920), "card": (480, 800, 1200), "gallery": (480, 800, 1200),
          "portrait": (480, 800), "square": (480,), "band": (800, 1200, 1600, 1920)}
QUALITY = {"avif": 50, "webp": 74, "jpg": 78}


def _slug(src):
    p = Path(src)
    name = re.sub(r"[^a-z0-9]+", "-", p.stem.lower()).strip("-")
    parent = re.sub(r"[^a-z0-9]+", "-", p.parent.name.lower()).strip("-")
    return f"{parent}-{name}"


def _crop(im, ratio, focus):
    """Centre-weighted crop to ratio. focus = (x, y) in 0..1, the point kept in frame."""
    rw, rh = ratio
    w, h = im.size
    target = rw / rh
    fx, fy = focus
    if w / h > target:  # too wide: trim the sides
        nw = round(h * target)
        left = min(max(round(w * fx - nw / 2), 0), w - nw)
        return im.crop((left, 0, left + nw, h))
    nh = round(w / target)
    top = min(max(round(h * fy - nh / 2), 0), h - nh)
    return im.crop((0, top, w, top + nh))


def derive(src, kind, focus=(0.5, 0.5), widths=None, formats=("avif", "webp"), fallback=True):
    """Create the derivatives for `src`. Returns {"avif": [(path, w)], "webp": [...], "jpg": (path, w, h)}."""
    from PIL import Image
    ratio = RATIOS[kind]
    slug = _slug(src)
    out_dir = REPO / OUT / kind
    out_dir.mkdir(parents=True, exist_ok=True)
    with Image.open(REPO / src) as im0:
        ow = _crop(im0, ratio, focus).size[0]
    want = [w for w in (widths or WIDTHS[kind]) if w <= ow] or [ow]
    res = {"avif": [], "webp": [], "jpg": None}
    im = None
    for w in want:
        h = round(w * ratio[1] / ratio[0])
        for ext in formats:
            rel = f"{OUT}/{kind}/{slug}-{w}.{ext}"
            if not (REPO / rel).exists():
                if im is None:
                    with Image.open(REPO / src) as im0:
                        im = _crop(im0.convert("RGB"), ratio, focus)
                r = im.resize((w, h), Image.LANCZOS)
                if ext == "avif":
                    r.save(REPO / rel, "AVIF", quality=QUALITY["avif"])
                else:
                    r.save(REPO / rel, "WEBP", quality=QUALITY["webp"], method=6)
            res[ext].append((rel, w))
    if not fallback:
        return res
    # one JPEG fallback at the middle width
    w = want[min(1, len(want) - 1)]
    h = round(w * ratio[1] / ratio[0])
    rel = f"{OUT}/{kind}/{slug}-{w}.jpg"
    if not (REPO / rel).exists():
        if im is None:
            with Image.open(REPO / src) as im0:
                im = _crop(im0.convert("RGB"), ratio, focus)
        im.resize((w, h), Image.LANCZOS).save(REPO / rel, "JPEG", quality=QUALITY["jpg"], optimize=True, progressive=True)
    res["jpg"] = (rel, w, h)
    return res


def picture(src, kind, alt, *, sizes="100vw", eager=False, focus=(0.5, 0.5), cls="", widths=None, img_attrs=""):
    """<picture> with AVIF + WebP srcset and a JPEG fallback, width/height set, lazy unless eager."""
    d = derive(src, kind, focus, widths)
    ss = lambda items: ", ".join(f"/{p} {w}w" for p, w in items)
    jpg, w, h = d["jpg"]
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    pos = "" if focus == (0.5, 0.5) else f' style="object-position:{round(focus[0] * 100)}% {round(focus[1] * 100)}%"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture{c}><source type="image/avif" srcset="{ss(d["avif"])}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{ss(d["webp"])}" sizes="{sizes}">'
            f'<img src="/{jpg}" width="{w}" height="{h}" alt="{H.escape(alt, quote=True)}" {load} decoding="async"{pos}{img_attrs}></picture>')


def preload(src, kind, focus=(0.5, 0.5), sizes="100vw"):
    d = derive(src, kind, focus)
    ss = ", ".join(f"/{p} {w}w" for p, w in d["avif"])
    return f'<link rel="preload" as="image" type="image/avif" imagesrcset="{ss}" imagesizes="{sizes}" fetchpriority="high">'


def thumb(src, focus=(0.5, 0.5)):
    """144x96 WebP for the header dropdown rows (shown at 72x48). Returns the URL path."""
    from PIL import Image
    slug = _slug(src)
    rel = f"{OUT}/thumb/{slug}-144.webp"
    full = REPO / rel
    if not full.exists():
        full.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(REPO / src) as im0:
            im = _crop(im0.convert("RGB"), (3, 2), focus).resize((144, 96), Image.LANCZOS)
            im.save(full, "WEBP", quality=70, method=6)
    return "/" + rel
