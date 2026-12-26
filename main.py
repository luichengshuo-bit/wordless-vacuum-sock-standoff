"""Wordless western standoff between a round robot vacuum and one stubborn sock on a living-room rug."""

import math
import os
import struct
import zlib

W, H = 1024, 1024
FB = bytearray(W * H * 3)
INK = (34, 31, 30)


def span(y, x0, x1, c):
    if y < 0 or y >= H:
        return
    x0 = max(0, int(x0))
    x1 = min(W - 1, int(x1))
    if x1 < x0:
        return
    i = (y * W + x0) * 3
    n = x1 - x0 + 1
    FB[i:i + n * 3] = bytes(c) * n


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, int(y0)), min(H - 1, int(y1)) + 1):
        span(y, x0, x1, c)


def ell(cx, cy, rx, ry, c):
    if rx <= 0 or ry <= 0:
        return
    y0 = max(0, int(cy - ry))
    y1 = min(H - 1, int(cy + ry))
    for y in range(y0, y1 + 1):
        d = 1.0 - ((y - cy) / ry) ** 2
        if d >= 0:
            dx = rx * math.sqrt(d)
            span(y, cx - dx, cx + dx, c)


def oval(cx, cy, rx, ry, c, out=5):
    ell(cx, cy, rx + out, ry + out, INK)
    ell(cx, cy, rx, ry, c)


def poly(pts, c):
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H - 1, int(max(ys))) + 1):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            span(y, xs[i], xs[i + 1], c)


def thick(x0, y0, x1, y1, w, c):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1.0
    px, py = -dy * (w / 2) / L, dx * (w / 2) / L
    poly([(x0 + px, y0 + py), (x1 + px, y1 + py),
          (x1 - px, y1 - py), (x0 - px, y0 - py)], c)
    ell(x0, y0, w / 2, w / 2, c)
    ell(x1, y1, w / 2, w / 2, c)


# Room, window, curtains, lamp
rect(0, 0, W - 1, 505, (222, 205, 178))
rect(620, 74, 934, 365, INK)
rect(630, 84, 924, 355, (156, 190, 201))
rect(774, 84, 782, 355, (238, 232, 215))
rect(630, 216, 924, 224, (238, 232, 215))
poly([(580, 62), (660, 62), (648, 386), (572, 386)], (96, 68, 80))
poly([(912, 62), (996, 62), (1002, 386), (918, 386)], (96, 68, 80))
rect(0, 506, W - 1, H - 1, (176, 132, 88))
for y in range(540, 1010, 58):
    rect(0, y, W - 1, y + 3, (143, 103, 68))

# Sofa behind the vacuum
rect(52, 398, 604, 584, INK)
rect(64, 342, 590, 546, (75, 86, 112))
rect(78, 454, 578, 560, (61, 70, 94))
oval(192, 432, 108, 57, (111, 124, 149), 5)
oval(444, 428, 112, 58, (111, 124, 149), 5)
rect(42, 486, 98, 592, INK)
rect(52, 494, 88, 582, (75, 86, 112))
rect(566, 478, 622, 592, INK)
rect(578, 486, 610, 582, (75, 86, 112))

# Floor lamp like a hitching-post sun
thick(944, 292, 944, 694, 16, INK)
ell(944, 700, 66, 21, INK)
ell(944, 697, 55, 13, (108, 82, 62))
poly([(902, 184), (986, 184), (1014, 294), (874, 294)], INK)
poly([(912, 194), (978, 194), (1002, 282), (886, 282)], (214, 157, 74))

# Rug with cream border and geometric diamonds
rect(64, 554, 968, 938, INK)
rect(74, 564, 958, 928, (232, 213, 169))
rect(92, 584, 940, 908, (180, 82, 58))
for x in range(74, 966, 28):
    thick(x, 554, x - 12, 570, 5, (232, 213, 169))
    thick(x, 922, x - 12, 938, 5, (232, 213, 169))
for y in (618, 880):
    for x in range(140, 900, 130):
        poly([(x, y - 22), (x + 34, y), (x, y + 22), (x - 34, y)], (121, 61, 55))
        poly([(x, y - 9), (x + 14, y), (x, y + 9), (x - 14, y)], (206, 116, 70))

# Main-street braided oval and hard shadows
oval(512, 744, 166, 63, (206, 116, 70), 4)
ell(220, 842, 190, 32, (61, 45, 42))
ell(748, 842, 110, 25, (61, 45, 42))
poly([(46, 812), (330, 764), (348, 790), (84, 858)], (117, 57, 49))
poly([(700, 774), (922, 742), (942, 766), (716, 808)], (117, 57, 49))

# Robot vacuum body
ells = oval(286, 712, 152, 91, (52, 58, 63), 8)
ell(286, 692, 138, 71, (88, 98, 104))
ell(286, 650, 39, 16, INK)
ell(286, 647, 31, 10, (88, 98, 104))
# Bumper and visor
poly([(146, 726), (424, 720), (418, 772), (286, 802), (160, 774)], (42, 48, 54))
oval(350, 684, 57, 33, (28, 34, 40), 5)
ell(368, 684, 24, 7, (104, 231, 232))
ell(384, 684, 5, 7, (12, 24, 28))
ell(302, 676, 11, 11, INK)
ell(302, 676, 7, 7, (238, 74, 64))

# Vacuum side brushes like hands near holsters
def brush(hx, hy, bx, by, angs):
    thick(hx, hy, bx, by, 14, INK)
    ell(hx, hy, 13, 13, INK)
    ell(hx, hy, 8, 8, (232, 204, 122))
    for a in angs:
        ex = bx + math.cos(a) * 46
        ey = by + math.sin(a) * 38
        thick(bx, by, ex, ey, 5, (232, 204, 122))

brush(402, 770, 430, 778, (-1.05, -0.55, 0.0, 0.55))
brush(204, 782, 190, 806, (2.1, 2.55, 3.0, 3.45))
ell(468, 800, 17, 11, (214, 190, 154))
ell(492, 788, 11, 8, (214, 190, 154))
ell(450, 822, 13, 8, (214, 190, 154))

# One lone stubborn sock
poly([(720, 560), (808, 552), (827, 646), (826, 746), (862, 782),
      (854, 838), (694, 838), (660, 808), (668, 772), (724, 752), (738, 664)], INK)
ell(762, 558, 47, 35, INK)
ell(700, 802, 50, 39, INK)
ell(836, 798, 38, 40, INK)

poly([(733, 577), (797, 571), (814, 650), (812, 738), (848, 785),
      (840, 824), (704, 824), (678, 803), (685, 787), (738, 764), (749, 670)], (238, 225, 194))
ell(762, 573, 35, 25, (238, 225, 194))
ell(704, 802, 37, 27, (238, 225, 194))
ell(832, 801, 26, 28, (238, 225, 194))
ell(700, 809, 26, 17, (185, 174, 158))
ell(829, 802, 21, 23, (185, 174, 158))
ell(818, 714, 13, 23, INK)
ell(816, 714, 9, 18, (238, 225, 194))

# Rolled cuff, squint, mouth and insolent red thread
ell(762, 595, 52, 23, INK)
ell(762, 593, 44, 16, (210, 199, 172))
thick(734, 642, 770, 648, 8, INK)
thick(812, 638, 782, 648, 8, INK)
thick(744, 668, 768, 664, 8, INK)
thick(804, 665, 780, 662, 8, INK)
thick(744, 700, 764, 694, 7, INK)
thick(764, 694, 788, 702, 7, INK)
thick(754, 698, 708, 712, 9, (206, 66, 60))
thick(716, 709, 696, 724, 6, (206, 66, 60))
thick(716, 709, 700, 700, 6, (206, 66, 60))
ell(710, 616, 8, 13, (126, 190, 221))
poly([(706, 600), (714, 598), (710, 607)], (126, 190, 221))

# Dust bunny tumbleweed and center tension puff
ell(886, 792, 30, 26, INK)
ell(886, 790, 24, 20, (154, 143, 131))
for a in range(0, 360, 45):
    r = math.radians(a)
    thick(886, 790, 886 + math.cos(r) * 37, 790 + math.sin(r) * 31, 4, (154, 143, 131))
ell(500, 818, 24, 13, (214, 190, 154))
ell(528, 806, 15, 9, (214, 190, 154))
ell(478, 832, 18, 8, (214, 190, 154))

# Foreground corner framing
poly([(0, 930), (0, 1023), (108, 1023)], (45, 43, 48))
poly([(1023, 918), (1023, 1023), (914, 1023)], (45, 43, 48))

# PNG encoding
def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)

raw = bytearray()
for y in range(H):
    raw.append(0)
    raw.extend(FB[y * W * 3:(y + 1) * W * 3])
png = b"\x89PNG\r\n\x1a\n"
png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
png += chunk(b"IEND", b"")

try:
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.png"
    with open(out, "wb") as f:
        f.write(png)
except OSError:
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    with open(out, "wb") as f:
        f.write(png)
