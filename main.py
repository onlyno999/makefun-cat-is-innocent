"""One image: a perfectly innocent cat beside the evidence.

Pure standard library PNG writer, so the grader needs no imaging package.
The joke: a haloed cat sits primly upright while a trail of white paw
prints leads from its paws straight to a tipped-over milk bottle.
"""
import os
import struct
import zlib

W = H = 1024
pixels = bytearray(W * H * 3)


def put(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        pixels[i:i + 3] = bytes(color)


def rect(x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            pixels[i:i + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, color)


def ring(cx, cy, rx, ry, width, color):
    for y in range(cy - ry - width, cy + ry + width + 1):
        for x in range(cx - rx - width, cx + rx + width + 1):
            d = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if 1 <= d <= (1 + width / min(rx, ry)) ** 2:
                put(x, y, color)


def triangle(ax, ay, bx, by, cx, cy, color):
    minx, maxx = min(ax, bx, cx), max(ax, bx, cx)
    miny, maxy = min(ay, by, cy), max(ay, by, cy)
    area = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    for y in range(miny, maxy + 1):
        for x in range(minx, maxx + 1):
            w1 = ((by - cy) * (x - cx) + (cx - bx) * (y - cy)) / area
            w2 = ((cy - ay) * (x - cx) + (ax - cx) * (y - cy)) / area
            if w1 >= 0 and w2 >= 0 and w1 + w2 <= 1:
                put(x, y, color)


def thick_line(x0, y0, x1, y1, width, color):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, width, width, color)


def paw(cx, cy, scale, color):
    ellipse(cx, cy, int(26 * scale), int(20 * scale), color)
    for dx, dy in [(-30, -22), (-10, -32), (12, -32), (32, -20)]:
        ellipse(cx + int(dx * scale), cy + int(dy * scale),
                int(11 * scale), int(14 * scale), color)


def draw():
    wall = (250, 238, 214)
    floor = (196, 150, 105)
    rect(0, 0, W, 700, wall)
    rect(0, 700, W, H, floor)
    for x in range(0, W, 128):
        rect(x, 700, x + 4, H, (170, 128, 88))
    # rug under the suspect
    ellipse(430, 880, 330, 105, (178, 74, 74))
    ellipse(430, 880, 285, 82, (205, 105, 95))

    cat = (245, 166, 80)
    cream = (255, 240, 214)
    dark = (70, 48, 32)
    # tail curled neatly around, tail tip dipped in milk
    thick_line(640, 860, 760, 920, 26, cat)
    thick_line(760, 920, 700, 950, 24, cat)
    ellipse(688, 952, 34, 22, (255, 255, 255))
    # body sitting prim and upright
    ellipse(430, 720, 185, 215, cat)
    ellipse(430, 770, 115, 150, cream)
    # front legs together, paws spotless and side by side
    rect(368, 800, 418, 945, cat)
    rect(442, 800, 492, 945, cat)
    ellipse(393, 950, 42, 24, cream)
    ellipse(467, 950, 42, 24, cream)
    # head, ears, serene closed eyes
    triangle(300, 330, 330, 150, 430, 270, cat)
    triangle(560, 330, 530, 150, 430, 270, cat)
    triangle(322, 300, 340, 195, 405, 265, (250, 190, 190))
    triangle(538, 300, 520, 195, 455, 265, (250, 190, 190))
    ellipse(430, 420, 190, 165, cat)
    ellipse(430, 485, 105, 80, cream)
    for stripe_x in (375, 430, 485):
        thick_line(stripe_x, 268, stripe_x, 318, 9, (215, 130, 55))
    # wide innocent eyes, gazing up and away from the bottle
    for ex in (352, 508):
        ellipse(ex, 425, 26, 34, (255, 255, 255))
        ellipse(ex - 9, 414, 13, 18, dark)
        ellipse(ex - 13, 406, 5, 7, (255, 255, 255))
    triangle(412, 472, 448, 472, 430, 495, (235, 120, 140))
    thick_line(430, 495, 430, 515, 6, dark)
    thick_line(430, 515, 400, 532, 6, dark)
    thick_line(430, 515, 460, 532, 6, dark)
    # whiskers, one carrying a drop of milk
    for dy in (-18, 0, 18):
        thick_line(330, 480 + dy, 185, 455 + dy * 2, 4, (255, 255, 255))
        thick_line(530, 480 + dy, 675, 455 + dy * 2, 4, (255, 255, 255))
    ellipse(662, 478, 17, 24, (255, 255, 255))
    # a milk moustache the cat has not noticed
    ellipse(398, 522, 34, 13, (255, 255, 255))
    ellipse(462, 522, 34, 13, (255, 255, 255))
    # halo: far too innocent, with sparkles for emphasis
    ring(430, 150, 105, 30, 13, (250, 205, 70))
    for sx, sy in [(285, 120), (575, 105), (430, 72)]:
        thick_line(sx - 18, sy, sx + 18, sy, 5, (250, 205, 70))
        thick_line(sx, sy - 18, sx, sy + 18, 5, (250, 205, 70))

    # the evidence: tipped milk bottle and puddle
    ellipse(855, 905, 150, 62, (255, 255, 255))
    ellipse(790, 935, 95, 38, (255, 255, 255))
    # bottle lying on its side, cap off, milk still escaping
    rect(815, 825, 965, 920, (240, 248, 255))
    rect(815, 825, 860, 920, (90, 150, 220))
    rect(770, 845, 820, 900, (240, 248, 255))
    ellipse(765, 872, 16, 30, (220, 60, 60))
    ellipse(720, 830, 26, 14, (220, 60, 60))
    thick_line(880, 840, 950, 840, 7, (200, 220, 240))
    # paw-print trail from the puddle to the cat
    paw(720, 905, 1.0, (255, 255, 255))
    paw(640, 955, 0.95, (255, 255, 255))
    paw(560, 905, 0.9, (255, 255, 255))
    paw(505, 962, 0.85, (255, 255, 255))


def save_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(pixels[y * W * 3:(y + 1) * W * 3])

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(
            ">I", zlib.crc32(body) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as handle:
        handle.write(png)


def main():
    draw()
    os.makedirs("/output", exist_ok=True)
    save_png("/output/entry.png")
    print("Wrote /output/entry.png")


if __name__ == "__main__":
    main()
