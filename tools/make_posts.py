"""Profit Plainly post renderer.

Usage: python3 make_posts.py posts.json OUTDIR
posts.json: list of posts:
  {"slug": "...", "slides": [{"kind": "cover"|"body"|"cta", "title": "...", "body": "...", "big": "..."}],
   "pin": {"title": "...", "bullets": ["..",".."], "cta": "..."}}
Renders OUTDIR/<slug>/ig-01.png ... (1080x1350) and OUTDIR/<slug>/pin.png (1000x1500).
"""
import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

BG = (18, 61, 48)
CREAM = (246, 241, 228)
GOLD = (232, 184, 74)
INK = (18, 61, 48)
FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/inter", os.path.dirname(__file__) + "/fonts"]


def font(weight, size):
    name = {"bold": "Inter-Bold", "med": "Inter-Medium", "reg": "Inter-Regular"}[weight]
    for d in FONT_DIRS:
        for ext in (".otf", ".ttf"):
            p = os.path.join(d, name + ext)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def wrap(draw, text, f, width):
    lines = []
    for para in text.split("\n"):
        if not para.strip():
            lines.append("")
            continue
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=f) <= width:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def draw_lines(d, lines, f, x, y, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def footer(d, W, H, idx, total, dark):
    col = GOLD if dark else INK
    d.text((80, H - 90), "PROFIT PLAINLY", font=font("bold", 26), fill=col)
    if total > 1:
        t = f"{idx}/{total}"
        f = font("med", 26)
        d.text((W - 80 - d.textlength(t, font=f), H - 90), t, font=f, fill=col)


def ig_slide(s, idx, total):
    W, H = 1080, 1350
    kind = s["kind"]
    dark = kind in ("cover", "cta")
    img = Image.new("RGB", (W, H), BG if dark else CREAM)
    d = ImageDraw.Draw(img)
    fg = CREAM if dark else INK
    if kind == "cover":
        f = font("bold", 92)
        lines = wrap(d, s["title"], f, W - 160)
        y = (H - len(lines) * 108) // 2 - 80
        y = draw_lines(d, lines, f, 80, y, CREAM, 108)
        if s.get("body"):
            draw_lines(d, wrap(d, s["body"], font("med", 40), W - 160), font("med", 40), 80, y + 40, GOLD, 54)
        d.text((80, H - 170), "Swipe →", font=font("med", 34), fill=GOLD)
    elif kind == "body":
        d.rectangle([80, 120, 200, 132], fill=GOLD)
        y = 200
        f = font("bold", 72)
        y = draw_lines(d, wrap(d, s["title"], f, W - 160), f, 80, y, INK, 88) + 30
        if s.get("big"):
            fb = font("bold", 150)
            d.text((80, y), s["big"], font=fb, fill=(160, 110, 20))
            y += 190
        fbody = font("reg", 50)
        draw_lines(d, wrap(d, s.get("body", ""), fbody, W - 160), fbody, 80, y, (40, 40, 40), 72)
    else:  # cta
        f = font("bold", 80)
        y = draw_lines(d, wrap(d, s["title"], f, W - 160), f, 80, 300, CREAM, 96) + 40
        fbody = font("med", 42)
        y = draw_lines(d, wrap(d, s.get("body", ""), fbody, W - 160), fbody, 80, y, CREAM, 60) + 50
        d.rounded_rectangle([80, y, W - 80, y + 120], radius=60, fill=GOLD)
        btn = "Link in bio ↑"
        fb = font("bold", 46)
        d.text(((W - d.textlength(btn, font=fb)) / 2, y + 32), btn, font=fb, fill=INK)
    footer(d, W, H, idx, total, dark)
    return img


def pin(p):
    W, H = 1000, 1500
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f = font("bold", 84)
    y = draw_lines(d, wrap(d, p["title"], f, W - 140), f, 70, 120, CREAM, 100) + 50
    d.rounded_rectangle([70, y, W - 70, y + 8], radius=4, fill=GOLD)
    y += 60
    fb = font("med", 44)
    for b in p["bullets"]:
        d.ellipse([70, y + 16, 92, y + 38], fill=GOLD)
        y = draw_lines(d, wrap(d, b, fb, W - 200), fb, 120, y, CREAM, 60) + 30
    fc = font("bold", 44)
    cy = H - 300
    d.rounded_rectangle([70, cy, W - 70, cy + 130], radius=65, fill=GOLD)
    lines = wrap(d, p["cta"], fc, W - 220)
    ly = cy + (130 - len(lines) * 54) / 2
    for ln in lines:
        d.text(((W - d.textlength(ln, font=fc)) / 2, ly), ln, font=fc, fill=INK)
        ly += 54
    d.text((70, H - 110), "PROFIT PLAINLY", font=font("bold", 30), fill=GOLD)
    return img


def main(spec, out):
    posts = json.load(open(spec))
    for p in posts:
        od = os.path.join(out, p["slug"])
        os.makedirs(od, exist_ok=True)
        n = len(p["slides"])
        for i, s in enumerate(p["slides"], 1):
            ig_slide(s, i, n).save(os.path.join(od, f"ig-{i:02d}.png"))
        pin(p["pin"]).save(os.path.join(od, "pin.png"))
        print("rendered", p["slug"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
