"""Deny Everything: The Cat on the Keyboard.

One-frame picture entry: a cat caught sitting on a keyboard, one paw
planted on the keys, the other raised in denial, gibberish glowing on
the monitor behind it -- and its tail pressing ENTER on an email to
everyone. Drawn with Pillow primitives at 1024x1024 so the gag reads
at thumbnail size: huge face, huge paw, huge gibberish.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INK = (43, 30, 46)          # warm near-black outline
ORANGE = (245, 155, 60)     # tabby coat
ORANGE_D = (214, 116, 34)   # tabby stripes / shading
CREAM = (255, 238, 214)     # muzzle, belly, paws
PINK = (244, 130, 150)      # nose, toe beans, blush
SCREEN = (196, 240, 244)    # monitor glow
KEY = (238, 232, 222)       # keycaps
KEY_D = (196, 188, 176)
GLOW = (255, 209, 66)       # pressed keys
RED = (226, 59, 59)


def font(size, bold=True):
    """Best available bold font at a size; never fails."""
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ]
    if not bold:
        names = [n.replace("-Bold", "") for n in names]
    for path in names:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def mono(size):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
    if os.path.exists(path):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return font(size)


def rr(d, box, radius, **kw):
    d.rounded_rectangle(box, radius=radius, **kw)


def ellipse(d, box, **kw):
    d.ellipse(box, **kw)


def thick_line(d, pts, fill, width):
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        r = width / 2
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def background(d):
    # Vertical gradient: dark room up top, warm desk glow below.
    top, mid, bot = (26, 28, 64), (44, 48, 96), (92, 62, 78)
    for y in range(H):
        t = y / H
        if t < 0.62:
            a, b, u = top, mid, t / 0.62
        else:
            a, b, u = mid, bot, (t - 0.62) / 0.38
        d.line([(0, y), (W, y)],
               fill=tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3)))
    # Spotlight halo behind the cat so the face pops at thumbnail size.
    for r, col in [(430, (70, 74, 128)), (360, (92, 94, 150)),
                   (295, (118, 116, 172))]:
        ellipse(d, [370 - r, 430 - r, 370 + r, 430 + r], fill=col)
    # A few wall stars / dust sparkles.
    for x, y, s in [(90, 90, 10), (180, 170, 7), (60, 300, 8),
                    (950, 540, 8), (880, 600, 6)]:
        d.polygon([(x, y - s), (x + s // 3, y - s // 3), (x + s, y),
                   (x + s // 3, y + s // 3), (x, y + s),
                   (x - s // 3, y + s // 3), (x - s, y),
                   (x - s // 3, y - s // 3)], fill=(255, 226, 140))


def monitor(d):
    # Monitor behind the cat, right side, screen full of gibberish.
    rr(d, [452, 52, 996, 486], 26, fill=(24, 24, 38), outline=INK, width=8)
    rr(d, [476, 76, 972, 430], 14, fill=SCREEN)
    # Window bar with traffic-light dots.
    rr(d, [476, 76, 972, 128], 14, fill=(150, 205, 220))
    d.rectangle([476, 112, 972, 128], fill=(150, 205, 220))
    for i, col in enumerate([(240, 96, 96), (250, 200, 80), (110, 210, 130)]):
        ellipse(d, [496 + i * 42, 90, 524 + i * 42, 118], fill=col)
    d.text((640, 88), "mail", font=font(34), fill=(40, 70, 90))
    # The gibberish the cat just typed, big and glowing-dark.
    lines = ["asdfghjkl;;", "qwertyuiop]", "zxcvbnm,,,,"]
    for i, line in enumerate(lines):
        d.text((612, 142 + i * 60), line, font=mono(46), fill=(28, 60, 96))
    # Blinking cursor block after the last line.
    d.rectangle([612, 322, 642, 372], fill=(28, 60, 96))
    # The twist: it already sent. Kept right of the cat's head so the
    # whole banner reads at thumbnail size.
    rr(d, [600, 384, 958, 424], 10, fill=RED)
    d.text((614, 392), "SENT TO EVERYONE!", font=font(28),
           fill=(255, 255, 255))
    # Stand.
    d.polygon([(690, 486), (760, 486), (790, 548), (660, 548)],
              fill=(24, 24, 38), outline=INK)
    rr(d, [610, 540, 840, 566], 12, fill=(24, 24, 38), outline=INK, width=6)


def keyboard(d):
    # Big foreground keyboard slab in slight perspective.
    d.polygon([(28, 748), (996, 692), (1010, 1006), (14, 1006)],
              fill=(52, 48, 74), outline=INK, width=10)
    d.polygon([(28, 748), (996, 692), (1000, 736), (24, 792)],
              fill=(74, 68, 102))
    rows = ["1234567890", "QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    pressed = {(2, 0), (2, 1), (2, 2), (3, 3), (3, 4), (1, 6), (1, 7)}
    for r, row in enumerate(rows):
        y = 800 + r * 52 - r * r * 2
        skew = r * 14
        for c, ch in enumerate(row):
            x = 52 + c * 92 + skew
            lift = 6 if (r, c) in pressed else 0
            fill = GLOW if (r, c) in pressed else KEY
            rr(d, [x, y + lift, x + 80, y + 44 + lift], 10,
               fill=fill, outline=KEY_D, width=3)
            d.text((x + 26, y + 6 + lift), ch, font=font(30),
                   fill=(90, 84, 96))
    # Spacebar, half sat on.
    rr(d, [300, 962, 700, 1000], 10, fill=KEY, outline=KEY_D, width=3)
    # ENTER key at right, glowing red under the tail tip.
    rr(d, [836, 880, 986, 946], 12, fill=RED, outline=INK, width=5)
    d.text((846, 902), "ENTER", font=font(30), fill=(255, 255, 255))


def tail(d):
    # Tail curls from behind the body and its tip lands on ENTER.
    pts = []
    for i in range(41):
        t = i / 40
        x = 600 + 320 * t
        y = 700 - 150 * math.sin(t * math.pi * 0.85) + 235 * t * t
        pts.append((x, y))
    thick_line(d, pts, ORANGE, 54)
    # Outline-ish shading stripes along the tail.
    for t in (0.25, 0.45, 0.65, 0.85):
        x = 600 + 320 * t
        y = 700 - 150 * math.sin(t * math.pi * 0.85) + 235 * t * t
        thick_line(d, [(x - 8, y - 24), (x + 10, y + 24)], ORANGE_D, 16)
    # Cream tip pressing the key.
    ellipse(d, [862, 848, 948, 922], fill=CREAM, outline=INK, width=7)


def cat_body(d):
    # Sitting body, haunches spread over the keys.
    ellipse(d, [120, 540, 640, 900], fill=ORANGE, outline=INK, width=12)
    ellipse(d, [250, 640, 520, 900], fill=CREAM)          # belly
    # Haunch stripes.
    for x, y in [(170, 660), (160, 730), (580, 660), (596, 730)]:
        thick_line(d, [(x, y), (x + 46, y + 14)], ORANGE_D, 18)
    # Left hind paw splayed on the desk edge of the keyboard.
    ellipse(d, [96, 838, 268, 930], fill=CREAM, outline=INK, width=9)
    for i in range(3):
        x = 140 + i * 44
        thick_line(d, [(x, 862), (x, 900)], INK, 7)


def raised_paw(d):
    # The denial paw: raised beside the face, palm out, toe beans up.
    thick_line(d, [(210, 700), (128, 560)], ORANGE, 92)
    ellipse(d, [52, 430, 216, 612], fill=CREAM, outline=INK, width=11)
    # Toe beans.
    for x, y, r in [(92, 478, 17), (134, 462, 19), (176, 478, 17)]:
        ellipse(d, [x - r, y - r, x + r, y + r], fill=PINK)
    ellipse(d, [104, 512, 168, 574], fill=PINK)           # main pad
    # Little denial motion arcs.
    for r in (118, 152):
        d.arc([134 - r, 520 - r, 134 + r, 520 + r], start=150, end=235,
              fill=(255, 226, 140), width=10)


def planted_paw(d):
    # Front leg reaching down, paw planted flat on the glowing keys.
    thick_line(d, [(492, 650), (562, 800)], INK, 122)
    thick_line(d, [(492, 650), (562, 800)], ORANGE, 100)
    ellipse(d, [452, 776, 690, 904], fill=CREAM, outline=INK, width=11)
    for i in range(3):                                    # toe separations
        x = 516 + i * 58
        thick_line(d, [(x, 812), (x - 4, 862)], INK, 8)
    # Pressed-key sparkles around the paw.
    for x, y in [(430, 800), (706, 820), (660, 760)]:
        d.polygon([(x, y - 18), (x + 6, y - 6), (x + 18, y), (x + 6, y + 6),
                   (x, y + 18), (x - 6, y + 6), (x - 18, y), (x - 6, y - 6)],
                  fill=GLOW, outline=INK)


def head(d):
    cx, cy, r = 378, 428, 218
    # Ears, slightly flattened back in caught-in-the-act guilt.
    d.polygon([(cx - 196, cy - 96), (cx - 226, cy - 262), (cx - 52, cy - 186)],
              fill=ORANGE, outline=INK, width=12)
    d.polygon([(cx + 196, cy - 96), (cx + 226, cy - 262), (cx + 52, cy - 186)],
              fill=ORANGE, outline=INK, width=12)
    d.polygon([(cx - 178, cy - 122), (cx - 192, cy - 216), (cx - 96, cy - 168)],
              fill=PINK)
    d.polygon([(cx + 178, cy - 122), (cx + 192, cy - 216), (cx + 96, cy - 168)],
              fill=PINK)
    # Face.
    ellipse(d, [cx - r, cy - r, cx + r, cy + r], fill=ORANGE,
            outline=INK, width=13)
    # Forehead tabby stripes.
    for dx in (-64, 0, 64):
        thick_line(d, [(cx + dx, cy - r + 26), (cx + dx, cy - r + 92)],
                   ORANGE_D, 20)
    # Cheek stripes.
    for sx in (-1, 1):
        for i in range(2):
            y = cy + 30 + i * 52
            thick_line(d, [(cx + sx * (r - 18), y),
                           (cx + sx * (r - 92), y + 16)], ORANGE_D, 16)
    # Cream muzzle.
    ellipse(d, [cx - 128, cy + 52, cx + 128, cy + 196], fill=CREAM)
    # Raised innocent brows, angled up toward the middle.
    d.arc([cx - 168, cy - 150, cx - 28, cy - 40], start=195, end=330,
          fill=INK, width=15)
    d.arc([cx + 28, cy - 150, cx + 168, cy - 40], start=210, end=345,
          fill=INK, width=15)
    # Huge eyes, pupils slid sideways toward the viewer: pure denial.
    for sx in (-1, 1):
        ex = cx + sx * 96
        ellipse(d, [ex - 62, cy - 96, ex + 62, cy + 52], fill=(255, 255, 255),
                outline=INK, width=9)
        px, py = ex + 30, cy - 34                     # side-eye pupils
        ellipse(d, [px - 30, py - 38, px + 30, py + 38], fill=INK)
        ellipse(d, [px + 2, py - 30, px + 24, py - 8],
                fill=(255, 255, 255))                 # catchlight
        ellipse(d, [px - 20, py + 12, px - 6, py + 26],
                fill=(255, 255, 255))
    # Nose and tiny open "o" mouth of protest.
    d.polygon([(cx - 26, cy + 84), (cx + 26, cy + 84), (cx, cy + 112)],
              fill=PINK, outline=INK, width=6)
    ellipse(d, [cx - 30, cy + 128, cx + 30, cy + 188], fill=(120, 44, 54),
            outline=INK, width=8)
    ellipse(d, [cx - 18, cy + 156, cx + 18, cy + 186], fill=PINK)  # tongue
    # Blush.
    for sx in (-1, 1):
        ellipse(d, [cx + sx * 150 - 44, cy + 74, cx + sx * 150 + 44,
                    cy + 122], fill=(250, 170, 150))
    # Whiskers, stiff with alarm.
    for sx in (-1, 1):
        for i, dy in enumerate((-14, 16, 46)):
            thick_line(d, [(cx + sx * 110, cy + 96 + dy // 2),
                           (cx + sx * 268, cy + 72 + dy)], INK, 7)
    # Sweat drops flying off: caught!
    for x, y, s in [(cx - 252, cy - 190, 30), (cx - 292, cy - 96, 22)]:
        d.polygon([(x, y - s), (x + s * 0.72, y + s * 0.55),
                   (x - s * 0.72, y + s * 0.55)], fill=(120, 205, 250),
                  outline=INK, width=5)
        ellipse(d, [x - s * 0.72, y + s * 0.1, x + s * 0.72, y + s * 1.15],
                fill=(120, 205, 250), outline=INK, width=5)


def speech(d):
    # Small denial bubble; the face carries it, this just seals it.
    rr(d, [30, 32, 408, 134], 42, fill=(255, 255, 255), outline=INK, width=9)
    d.polygon([(272, 126), (340, 126), (344, 198)], fill=(255, 255, 255),
              outline=INK, width=7)
    d.rectangle([270, 112, 342, 134], fill=(255, 255, 255))
    d.text((56, 56), "wasn't me.", font=font(52), fill=INK)


def main():
    img = Image.new("RGB", (W, H), (26, 28, 64))
    d = ImageDraw.Draw(img)
    background(d)
    monitor(d)
    keyboard(d)
    tail(d)
    cat_body(d)
    raised_paw(d)
    planted_paw(d)
    head(d)
    speech(d)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.png"
        img.save(out, optimize=True)
    except OSError:
        out = os.path.join(os.getcwd(), "entry.png")
        img.save(out, optimize=True)
    print(out, os.path.getsize(out))


if __name__ == "__main__":
    main()
