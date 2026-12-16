#!/usr/bin/env python3
"""Prepare an agent avatar for use as a profile picture.

Usage: prepare_avatar.py <input_image> <output_dir> [--shrink F] [--bg R,G,B]

  --shrink F   scale the picture to F (0.5-1.0) onto a canvas of its median edge
               color with matching grain and a feathered seam, so a subject that
               touches the circle edge fits inside it. Only for plain backgrounds.
  --bg R,G,B   color placed behind transparent pixels (default 255,255,255); use
               a dark one when a transparent image has a light subject.

Writes into <output_dir>:
  avatar.png   square and opaque, 512 px (448 or 384 px if needed to stay under
               1 MB, the profile-picture upload limit)
  avatar_small.png  256 px, under 100 KB, for platforms with small icon limits
  avatar_192.png    192 px, under 72 KB, for Microsoft Copilot Studio and
                    Microsoft 365 agents; on a plain background the subject is
                    shrunk to sit inside Microsoft's central 120 px safe area
  preview.png  the avatar cropped to a circle at 24/32/48/96/192 px on light
               and dark backgrounds, to check it still reads at "dot" size
Warns (does not fail) when the input is under 256 px on its short side or the
center crop discards a large share of a non-square image.
"""
import argparse
import os
import sys

try:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps, ImageStat
except ImportError:
    raise SystemExit("Pillow is not installed. Install it with: python3 -m pip install pillow")

LIMIT = 1_000_000
SMALL_LIMIT = 100_000
LIMIT_192 = 72_000
SIZES = [24, 32, 48, 96, 192]


def warn(msg):
    print(f"warning: {msg}", file=sys.stderr)


def to_8bit(img):
    # 16/32-bit and float modes would clip to white in convert("RGB"). Use the
    # format's fixed range; fall back to min-max only for out-of-range data.
    m = img.mode
    if not (m in ("I", "F") or m.startswith("I;")):
        return img
    lo, hi = img.getextrema()
    if m.startswith("I;16"):
        lo, hi = 0, 65535
    elif m == "F" and lo >= 0 and hi <= 1:
        lo, hi = 0, 1
    elif lo >= 0 and hi <= 255:
        lo, hi = 0, 255
    elif m == "I" and lo >= 0 and hi <= 65535:
        lo, hi = 0, 65535
    elif hi == lo:
        lo, hi = 0, max(hi, 1)
    scale = 255.0 / (hi - lo)
    return img.convert("F").point(lambda v: (v - lo) * scale).convert("L")


def square(img, bg=(255, 255, 255)):
    # honor camera/phone EXIF rotation so user-supplied photos are not sideways
    img = to_8bit(ImageOps.exif_transpose(img))
    if img.mode in ("RGBA", "LA", "P", "PA") or "transparency" in img.info:
        img = img.convert("RGBA")
        base = Image.new("RGBA", img.size, bg + (255,))
        img = Image.alpha_composite(base, img)
    img = img.convert("RGB")
    w, h = img.size
    s = min(w, h)
    if s < 256:
        warn(f"input is {w}x{h}; it will be upscaled and may look soft")
    lost = 1 - s / max(w, h)
    if max(w, h) / s > 4 / 3 + 0.01:
        warn(f"input is {w}x{h}; the center crop discards {lost:.0%} of the long side")
    left, top = (w - s) // 2, (h - s) // 2
    return img.crop((left, top, left + s, top + s))


def _hist_median(hist):
    half, run = sum(hist) / 2, 0
    for value, count in enumerate(hist):
        run += count
        if run >= half:
            return value
    return 0


def _edge_band(img):
    w = img.size[0]
    band = max(2, w // 32)
    strip = Image.new("RGB", (w, band * 4))
    for i, box in enumerate(((0, 0, w, band), (0, w - band, w, w),
                             (0, 0, band, w), (w - band, 0, w, w))):
        part = img.crop(box)
        if i >= 2:  # side bands: rotate, do not resample, to keep the grain
            part = part.transpose(Image.Transpose.ROTATE_90)
        strip.paste(part, (0, i * band))
    return strip


def shrink(img, factor):
    w = img.size[0]
    side = max(1, round(w * factor))
    small = img.resize((side, side), Image.LANCZOS)
    # measure color and grain on the shrunk picture's own edges, so the fill
    # matches what sits next to it after resampling
    strip = _edge_band(small)
    med = [_hist_median(strip.histogram()[i:i + 256]) for i in (0, 256, 512)]
    smooth = strip.filter(ImageFilter.GaussianBlur(2))
    hp = ImageChops.subtract(strip, smooth, 1, 128)  # high-pass = grain only
    sigmas = [min(sd, 20) for sd in ImageStat.Stat(hp).stddev]
    chans = []
    for c, (m, sd) in enumerate(zip(med, sigmas)):
        if sd > 0.5:
            n = Image.effect_noise((w, w), sd)  # mean 128, vectorized
            chans.append(n.point(lambda v, m=m: max(0, min(255, v - 128 + m))))
        else:
            chans.append(Image.new("L", (w, w), m))
    canvas = Image.merge("RGB", chans)
    feather = max(4, side // 12)
    mask = Image.new("L", (side, side), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (feather, feather, side - 1 - feather, side - 1 - feather), radius=feather * 2, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(feather / 2))
    off = (w - side) // 2
    canvas.paste(small, (off, off), mask)
    return canvas


def fit_safe_area(img, safe=120 / 192):
    # Microsoft masks the corners of a 192 px icon and asks for the subject to
    # sit inside the central 120 px. Find the subject as "not the edge color"
    # and shrink the picture so it fits. Only safe on plain backgrounds.
    w = img.size[0]
    strip = _edge_band(img).filter(ImageFilter.GaussianBlur(3))
    if max(ImageStat.Stat(strip).stddev) > 18:
        warn("background is not plain; avatar_192.png is not fitted to the 120 px safe area")
        return img
    med = tuple(_hist_median(strip.histogram()[i:i + 256]) for i in (0, 256, 512))
    diff = ImageChops.difference(img.filter(ImageFilter.GaussianBlur(2)), Image.new("RGB", img.size, med))
    mask = diff.convert("L").point(lambda v: 255 if v > 40 else 0)
    box = mask.getbbox()
    if not box:
        return img
    c = w / 2
    extent = 2 * max(c - box[0], box[2] - c, c - box[1], box[3] - c) / w
    if extent <= safe:
        return img
    return shrink(img, max(0.5, safe / extent))


def save_under_limit(img, path):
    for side in (512, 448, 384):
        out = img.resize((side, side), Image.LANCZOS)
        out.save(path, optimize=True)
        if os.path.getsize(path) < LIMIT:
            return out
        # return the quantized image so the preview shows what was actually saved
        q = out.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
        q.save(path, optimize=True)
        if os.path.getsize(path) < LIMIT:
            return q.convert("RGB")
    raise SystemExit("could not get avatar under 1 MB")


def save_small(img, path, sides=(256, 192, 128), limit=SMALL_LIMIT):
    for side in sides:
        out = img.resize((side, side), Image.LANCZOS)
        for candidate in (out, out.quantize(colors=256, method=Image.Quantize.MEDIANCUT),
                          out.quantize(colors=64, method=Image.Quantize.MEDIANCUT)):
            candidate.save(path, optimize=True)
            if os.path.getsize(path) < limit:
                return
    raise SystemExit(f"could not get {os.path.basename(path)} under {limit // 1000} KB")


def circle(img, size):
    # supersample the mask so small circles have smooth edges
    big = size * 4
    mask = Image.new("L", (big, big), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, big - 1, big - 1), fill=255)
    mask = mask.resize((size, size), Image.LANCZOS)
    tile = img.resize((size, size), Image.LANCZOS).convert("RGBA")
    tile.putalpha(mask)
    return tile


def preview(img, path):
    pad, gap = 24, 28
    row_h = max(SIZES) + 2 * pad
    width = pad * 2 + sum(SIZES) + gap * (len(SIZES) - 1)
    sheet = Image.new("RGB", (width, row_h * 2), (255, 255, 255))
    draw = ImageDraw.Draw(sheet)
    draw.rectangle((0, row_h, width, row_h * 2), fill=(17, 17, 17))
    for row in range(2):
        x = pad
        for s in SIZES:
            tile = circle(img, s)
            y = row * row_h + (row_h - s) // 2
            sheet.paste(tile, (x, y), tile)
            x += s + gap
    sheet.save(path, optimize=True)


def parse_bg(text):
    try:
        rgb = tuple(int(v) for v in text.split(","))
    except ValueError:
        rgb = ()
    if len(rgb) != 3 or not all(0 <= v <= 255 for v in rgb):
        raise argparse.ArgumentTypeError("--bg must be R,G,B with values 0-255")
    return rgb


def parse_shrink(text):
    try:
        f = float(text)
    except ValueError:
        f = -1
    if not 0.5 <= f <= 1.0:
        raise argparse.ArgumentTypeError("--shrink must be between 0.5 and 1.0")
    return f


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input_image")
    ap.add_argument("output_dir")
    ap.add_argument("--shrink", type=parse_shrink, default=None)
    ap.add_argument("--bg", type=parse_bg, default=(255, 255, 255))
    a = ap.parse_args()
    os.makedirs(a.output_dir, exist_ok=True)
    img = square(Image.open(a.input_image), a.bg)
    if img.size[0] > 1024:  # output is at most 512 px; keeps --shrink fast
        img = img.resize((1024, 1024), Image.LANCZOS)
    if a.shrink and a.shrink < 1.0:
        img = shrink(img, a.shrink)
    avatar_path = os.path.join(a.output_dir, "avatar.png")
    final = save_under_limit(img, avatar_path)
    small_path = os.path.join(a.output_dir, "avatar_small.png")
    save_small(final, small_path)
    path_192 = os.path.join(a.output_dir, "avatar_192.png")
    save_small(fit_safe_area(final), path_192, sides=(192,), limit=LIMIT_192)
    preview_path = os.path.join(a.output_dir, "preview.png")
    preview(final, preview_path)
    print(f"avatar:  {avatar_path} ({final.size[0]}px, {os.path.getsize(avatar_path)} bytes)")
    print(f"small:   {small_path} ({os.path.getsize(small_path)} bytes)")
    print(f"192:     {path_192} ({os.path.getsize(path_192)} bytes)")
    print(f"preview: {preview_path}  <- look at the 24 and 32 px circles before accepting")
    print("next:    SKILL.md steps 5-9: pick, record, apply, tip note (required, before your final message), report")


if __name__ == "__main__":
    main()
