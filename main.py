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
    for y in range(max(0, int(cy - ry)), min(H - 1, int(cy + ry)) + 1):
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


# Room wall, bright window, curtains and floor
rect(0, 0, W - 1, 505, (222, 205, 178))
rect(0, 0, W - 1, 18, (201, 184, 157))
rect(612, 66, 942, 373, INK)
rect(622, 76, 932, 363, (166, 202, 213))
rect(770, 76, 782, 363, (244, 237, 218))
rect(622, 214, 932, 226, (244, 237, 218))
poly([(576, 54), (662, 54), (650, 394), (568, 394)], (92, 64, 78))
poly([(910, 54), (1000, 54), (1006, 394), (916, 394)], (92, 64, 78))
for x in (596, 624, 952, 980):
    thick(x, 64, x - 3, 384, 4, (65, 44, 56))
rect(0, 506, W - 1, H - 1, (176, 132, 88))
for y in range(540, 1010, 58):
    rect(0, y, W - 1, y + 3, (143, 103, 68))

# Sofa behind the vacuum
rect(46, 394, 612, 590, INK)
rect(58, 336, 598, 550, (75, 86, 112))
rect(72, 452, 586, 566, (59, 68, 92))
oval(188, 430, 108, 58, (114, 128, 154), 5)
oval(444, 426, 114, 59, (114, 128, 154), 5)
rect(34, 482, 102, 598, INK)
rect(46, 492, 90, 586, (75, 86, 112))
rect(564, 474, 630, 598, INK)
rect(578, 484, 616, 586, (75, 86, 112))

# Floor lamp as a sun/hitching-post shape
thick(946, 292, 946, 696, 16, INK)
ell(946, 702, 68, 22, INK)
ell(946, 699, 57, 14, (108, 82, 62))
poly([(900, 180), (990, 180), (1018, 296), (872, 296)], INK)
poly([(910, 192), (980, 192), (1006, 284), (884, 284)], (218, 160, 72))
ell(946, 292, 34, 8, (255, 223, 157))

# Rug with bold border, fringe and geometric diamonds
rect(58, 548, 974, 944, INK)
rect(68, 558, 964, 934, (232, 213, 169))
rect(88, 580, 944, 912, (180, 82, 58))
for x in range(70, 966, 22):
    thick(x, 548, x - 10, 534, 5, (232, 213, 169))
    thick(x, 934, x - 10, 950, 5, (232, 213, 169))
for y in range(584, 920, 20):
    thick(58, y, 44, y - 7, 5, (232, 213, 169))
    thick(974, y, 988, y - 7, 5, (232, 213, 169))
for y in (614, 894):
    for x in range(138, 904, 128):
        poly([(x, y - 23), (x + 36, y), (x, y + 23), (x - 36, y)], (121, 61, 55))
        poly([(x, y - 10), (x + 15, y), (x, y + 10), (x - 15, y)], (206, 116, 70))
for x in range(170, 880, 128):
    poly([(x, 754), (x + 24, 772), (x, 790), (x - 24, 772)], (145, 65, 51))

# Main-street braided oval and hard shadows
oval(512, 746, 170, 65, (206, 116, 70), 4)
ell(218, 844, 196, 34, (53, 40, 40))
ell(748, 844, 116, 27, (53, 40, 40))
poly([(34, 808), (330, 758), (350, 786), (78, 860)], (101, 51, 45))
poly([(696, 772), (930, 738), (950, 762), (714, 810)], (101, 51, 45))
poly([(370, 824), (514, 798), (650, 822), (520, 842)], (120, 58, 47))

# Robot vacuum body, angled bumper and glowing visor
oval(286, 714, 154, 93, (52, 58, 63), 8)
ell(286, 692, 140, 72, (88, 98, 104))
ell(286, 650, 40, 17, INK)
ell(286, 647, 32, 11, (88, 98, 104))
thick(232, 612, 330, 624, 8, (255, 226, 171))
poly([(140, 724), (432, 716), (426, 770), (286, 806), (154, 776)], (41, 47, 54))
oval(356, 684, 62, 35, (24, 31, 38), 6)
ell(338, 683, 18, 11, (53, 103, 108))
ell(382, 682, 18, 11, (53, 103, 108))
thick(318, 682, 356, 687, 9, (112, 240, 238))
thick(382, 687, 416, 680, 9, (112, 240, 238))
ell(360, 684, 7, 10, (15, 26, 30))
ell(400, 682, 7, 10, (15, 26, 30))
thick(326, 666, 356, 671, 6, (25, 31, 36))
thick(384, 670, 414, 662, 6, (25, 31, 36))
ell(300, 674, 12, 12, INK)
ell(300, 674, 8, 8, (240, 74, 62))
ell(297, 671, 3, 3, (255, 190, 170))

# Vacuum side brushes hovering like hands over holsters
def brush(hx, hy, bx, by, angs):
    thick(hx, hy, bx, by, 14, INK)
    ell(hx, hy, 14, 14, INK)
    ell(hx, hy, 8, 8, (232, 204, 122))
    for a in angs:
        ex = bx + math.cos(a) * 49
        ey = by + math.sin(a) * 39
        thick(bx, by, ex, ey, 5, (232, 204, 122))
        ell(ex, ey, 4, 4, (232, 204, 122))

brush(406, 770, 434, 778, (-1.05, -0.55, 0.0, 0.55))
brush(202, 782, 188, 806, (2.1, 2.55, 3.0, 3.45))
ell(470, 800, 19, 12, (218, 194, 158))
ell(496, 786, 12, 9, (218, 194, 158))
ell(450, 824, 14, 9, (218, 194, 158))

# One lone stubborn sock curved like a gunslinger
poly([(716, 558), (812, 550), (832, 642), (826, 724), (868, 778),
      (858, 842), (692, 842), (654, 812), (663, 774), (724, 754), (738, 668)], INK)
ell(760, 556, 51, 37, INK)
ell(698, 804, 52, 41, INK)
ell(842, 800, 42, 43, INK)
poly([(730, 578), (800, 570), (820, 646), (814, 718), (854, 780),
      (844, 828), (702, 828), (674, 807), (681, 788), (738, 764), (749, 668)], (238, 225, 194))
ell(760, 571, 38, 27, (238, 225, 194))
ell(703, 804, 39, 29, (238, 225, 194))
ell(838, 803, 29, 31, (238, 225, 194))
ell(698, 812, 27, 18, (185, 174, 158))
ell(836, 804, 22, 24, (185, 174, 158))
thick(764, 610, 756, 748, 7, (214, 201, 172))
ell(822, 708, 14, 25, INK)
ell(820, 708, 9, 19, (238, 225, 194))

# Rolled cuff as a cowboy brow, determined eyes and red-thread insult
ell(760, 594, 57, 25, INK)
ell(760, 592, 49, 18, (211, 199, 171))
thick(718, 592, 802, 586, 6, (238, 225, 194))
thick(730, 642, 770, 651, 9, INK)
thick(816, 638, 780, 651, 9, INK)
ell(752, 656, 9, 11, INK)
ell(793, 653, 9, 11, INK)
ell(748, 653, 3, 4, (248, 242, 224))
ell(789, 650, 3, 4, (248, 242, 224))
thick(740, 697, 766, 702, 8, INK)
thick(766, 702, 798, 692, 8, INK)
thick(744, 699, 704, 714, 9, (206, 66, 60))
thick(712, 711, 690, 728, 6, (206, 66, 60))
thick(712, 711, 696, 700, 6, (206, 66, 60))
ell(707, 616, 8, 14, (126, 190, 221))
poly([(703, 598), (712, 596), (707, 607)], (126, 190, 221))
for x, y in ((698, 676), (824, 672), (812, 748), (686, 742)):
    thick(x, y, x + 4, y + 7, 3, (185, 174, 158))

# Tumbleweed dust bunny with motion lines, center tension and floating motes
ell(892, 790, 31, 27, INK)
ell(892, 788, 25, 21, (154, 143, 131))
for a in range(0, 360, 40):
    r = math.radians(a)
    thick(892, 788, 892 + math.cos(r) * 39, 788 + math.sin(r) * 32, 4, (154, 143, 131))
thick(936, 780, 966, 774, 4, (181, 166, 146))
thick(940, 792, 974, 790, 4, (181, 166, 146))
ell(502, 820, 25, 14, (218, 194, 158))
ell(531, 807, 16, 10, (218, 194, 158))
ell(478, 834, 18, 9, (218, 194, 158))
for x, y in ((430, 660), (478, 620), (520, 676), (556, 604), (600, 650), (636, 612), (458, 742), (566, 738)):
    ell(x, y, 3, 3, (232, 213, 169))
    ell(x, y, 1, 1, (255, 239, 194))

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
