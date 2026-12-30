import struct
import zlib
from pathlib import Path

OUT = Path(__file__).parent / "clawd.ico"
PREVIEW = Path(__file__).parent / "clawd_icon_preview.png"

BG = (45, 51, 70, 255)      # dark navy badge like user's sticker
BODY = (214, 190, 150, 255) # Safari Keren
EYE = (31, 26, 20, 255)
PECI = (21, 21, 26, 255)
SHINE = (47, 47, 56, 255)
TRIM = (184, 162, 122, 255)
BLUSH = (234, 134, 134, 255)
RED = (229, 57, 53, 255)
WHITE = (255, 255, 255, 255)
CLEAR = (0, 0, 0, 0)


def draw_clawd_grid():
    # 20x20 grid for rounded app badge
    g = [[CLEAR for _ in range(20)] for _ in range(20)]
    for y in range(20):
        for x in range(20):
            # Rounded square badge
            dx = max(0, 3 - x, x - 16)
            dy = max(0, 3 - y, y - 16)
            if dx * dx + dy * dy <= 9:
                g[y][x] = BG

    def fill(x0, y0, x1, y1, col):
        for yy in range(max(0, y0), min(20, y1)):
            for xx in range(max(0, x0), min(20, x1)):
                g[yy][xx] = col

    # Shift sprite to center nicely inside 20x20 badge
    ox, oy = 1, 3
    left, right, top, bottom = 3 + ox, 15 + ox, 3 + oy, 10 + oy

    # Legs (4)
    for col in (left + 1, left + 3, right - 4, right - 2):
        fill(col, bottom, col + 1, bottom + 2, BODY)
    # Arms
    fill(left - 2, top + 3, left, top + 5, BODY)
    fill(right, top + 3, right + 2, top + 5, BODY)
    # Body
    fill(left, top, right, bottom, BODY)
    # Safari pocket trims
    fill(left + 2, bottom - 2, left + 4, bottom - 1, TRIM)
    fill(right - 4, bottom - 2, right - 2, bottom - 1, TRIM)
    # Eyes + subtle blush
    ey = top + 2
    fill(left + 3, ey, left + 4, ey + 2, EYE)
    fill(right - 4, ey, right - 3, ey + 2, EYE)
    fill(left + 1, ey + 2, left + 3, ey + 3, BLUSH)
    fill(right - 3, ey + 2, right - 1, ey + 3, BLUSH)
    # Peci Hitam + shine
    fill(left + 1, top - 2, right - 1, top, PECI)
    fill(left + 2, top - 3, right - 2, top - 2, PECI)
    fill(left + 3, top - 2, right - 5, top - 1, SHINE)
    # Subtle Merah-Putih mini pin inside top-right corner
    fill(14, 2, 17, 3, RED)
    fill(14, 3, 17, 4, WHITE)
    return g


def encode_png(size, grid):
    raw = bytearray()
    r = size * 0.22
    pad = max(0, size * 0.02)
    for y in range(size):
        raw.append(0)  # filter type 0
        gy = min(19, (y * 20) // size)
        row = grid[gy]
        for x in range(size):
            # Smooth rounded-square app icon clip at target resolution
            dx = max(0.0, (pad + r) - x, x - (size - 1 - pad - r))
            dy = max(0.0, (pad + r) - y, y - (size - 1 - pad - r))
            dist = (dx * dx + dy * dy) ** 0.5
            if dist > r + 0.5:
                raw.extend(CLEAR)
                continue
            gx = min(19, (x * 20) // size)
            col = row[gx]
            if col == CLEAR:
                col = BG
            if dist > r - 0.5:
                alpha = int(max(0.0, min(1.0, (r + 0.5 - dist))) * 255)
                col = (col[0], col[1], col[2], alpha)
            raw.extend(col)

    def chunk(ctype, data):
        crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 9)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def build_ico(sizes, grid):
    pngs = [(s, encode_png(s, grid)) for s in sizes]
    header = struct.pack("<HHH", 0, 1, len(pngs))
    offset = 6 + 16 * len(pngs)
    entries = bytearray()
    body = bytearray()
    for s, data in pngs:
        b = 0 if s >= 256 else s
        entries.extend(struct.pack("<BBBBHHII", b, b, 0, 0, 1, 32, len(data), offset))
        body.extend(data)
        offset += len(data)
    return header + bytes(entries) + bytes(body)


grid = draw_clawd_grid()
OUT.write_bytes(build_ico([16, 32, 48, 64, 256], grid))
PREVIEW.write_bytes(encode_png(256, grid))
print("ICON_OK", OUT.stat().st_size)
