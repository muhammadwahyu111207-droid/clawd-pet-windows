import struct
import zlib

# Crisp 5x5 retro pixel font matching classic arcade bitmap style
FONT_5X5 = {
    "A": [".XXX.", "X...X", "XXXXX", "X...X", "X...X"],
    "B": ["XXXX.", "X...X", "XXXX.", "X...X", "XXXX."],
    "C": [".XXXX", "X....", "X....", "X....", ".XXXX"],
    "D": ["XXXX.", "X...X", "X...X", "X...X", "XXXX."],
    "E": ["XXXXX", "X....", "XXXX.", "X....", "XXXXX"],
    "F": ["XXXXX", "X....", "XXXX.", "X....", "X...."],
    "G": [".XXXX", "X....", "X..XX", "X...X", ".XXXX"],
    "H": ["X...X", "X...X", "XXXXX", "X...X", "X...X"],
    "I": [".XXX.", "..X..", "..X..", "..X..", ".XXX."],
    "J": ["..XXX", "...X.", "...X.", "X..X.", ".XX.."],
    "K": ["X...X", "X..X.", "XXX..", "X..X.", "X...X"],
    "L": ["X....", "X....", "X....", "X....", "XXXXX"],
    "M": ["X...X", "XX.XX", "X.X.X", "X...X", "X...X"],
    "N": ["X...X", "XX..X", "X.X.X", "X..XX", "X...X"],
    "O": [".XXX.", "X...X", "X...X", "X...X", ".XXX."],
    "P": ["XXXX.", "X...X", "XXXX.", "X....", "X...."],
    "Q": [".XXX.", "X...X", "X.X.X", "X..X.", ".XX.X"],
    "R": ["XXXX.", "X...X", "XXXX.", "X..X.", "X...X"],
    "S": [".XXXX", "X....", ".XXX.", "....X", "XXXX."],
    "T": ["XXXXX", "..X..", "..X..", "..X..", "..X.."],
    "U": ["X...X", "X...X", "X...X", "X...X", ".XXX."],
    "V": ["X...X", "X...X", "X...X", ".X.X.", "..X.."],
    "W": ["X...X", "X...X", "X.X.X", "XX.XX", "X...X"],
    "X": ["X...X", ".X.X.", "..X..", ".X.X.", "X...X"],
    "Y": ["X...X", ".X.X.", "..X..", "..X..", "..X.."],
    "Z": ["XXXXX", "...X.", "..X..", ".X...", "XXXXX"],
    "0": [".XXX.", "X..XX", "X.X.X", "XX..X", ".XXX."],
    "1": [".XX..", "..X..", "..X..", "..X..", ".XXX."],
    "2": [".XXX.", "X...X", "..XX.", ".X...", "XXXXX"],
    "3": ["XXXX.", "....X", ".XXX.", "....X", "XXXX."],
    "4": ["X...X", "X...X", "XXXXX", "....X", "....X"],
    "5": ["XXXXX", "X....", "XXXX.", "....X", "XXXX."],
    "6": [".XXX.", "X....", "XXXX.", "X...X", ".XXX."],
    "7": ["XXXXX", "...X.", "..X..", ".X...", ".X..."],
    "8": [".XXX.", "X...X", ".XXX.", "X...X", ".XXX."],
    "9": [".XXX.", "X...X", ".XXXX", "....X", ".XXX."],
    ".": [".....", ".....", ".....", "..X..", "..X.."],
    ",": [".....", ".....", ".....", "..X..", ".X..."],
    "!": ["..X..", "..X..", "..X..", ".....", "..X.."],
    "?": [".XXX.", "X...X", "..XX.", ".....", "..X.."],
    "'": ["..X..", "..X..", ".....", ".....", "....."],
    "-": [".....", ".....", ".XXX.", ".....", "....."],
    ":": [".....", "..X..", ".....", "..X..", "....."],
    ";": [".....", "..X..", ".....", "..X..", ".X..."],
    "/": ["....X", "...X.", "..X..", ".X...", "X...."],
    "%": ["XX..X", "...X.", "..X..", ".X...", "X..XX"],
    "+": [".....", "..X..", ".XXX.", "..X..", "....."],
    "~": [".....", ".X.X.", "X.X.X", ".....", "....."],
    "*": ["X.X.X", ".XXX.", "XXXXX", ".XXX.", "X.X.X"],
    " ": [".....", ".....", ".....", ".....", "....."],
}


def _hex(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def _clean(text):
    # Remove distracting asterisks and map curly quotes/ellipsis cleanly
    text = text.replace("…", "...").replace("•", "-").replace("♪", "").replace("*", "")
    out = []
    for ch in text.upper():
        if ch in FONT_5X5:
            out.append(ch)
        elif ch == "—":
            out.append("-")
        elif ch in ("\"", "`", "’"):
            out.append("'")
        else:
            out.append(" ")
    return " ".join("".join(out).split())


def _wrap(text, max_chars=24):
    words = _clean(text).split(" ")
    lines = []
    cur = ""
    for w in words:
        if not w:
            continue
        if not cur:
            cur = w
        elif len(cur) + 1 + len(w) <= max_chars:
            cur += " " + w
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def _encode_png(grid, w, h, scale):
    pw, ph = w * scale, h * scale
    raw = bytearray()
    for y in range(ph):
        raw.append(0)
        row = grid[y // scale]
        for x in range(pw):
            raw.extend(row[x // scale])

    def chunk(ctype, data):
        crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", pw, ph, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw), 6)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def _glyph_cols(ch):
    if ch == " ":
        return 2  # crisp compact word space!
    pat = FONT_5X5.get(ch, FONT_5X5[" "])
    cols = [c for c in range(5) if any(row[c] == "X" for row in pat)]
    if not cols:
        return 2
    return cols


def _line_width(line, gap_x=1):
    if not line:
        return 0
    total = 0
    for i, ch in enumerate(line):
        gc = _glyph_cols(ch)
        w = gc if isinstance(gc, int) else (gc[-1] - gc[0] + 1)
        total += w + (gap_x if i < len(line) - 1 else 0)
    return total


def render_pixel_bubble(text, fill, border, hi, txt_col, scale=2, max_chars=16, tail=True):
    lines = _wrap(text, max_chars)
    fill_c, bor_c, hi_c, txt_c = _hex(fill), _hex(border), _hex(hi), _hex(txt_col)
    clear = (0, 0, 0, 0)

    # Snug proportional pixel dimensions (before scaling)
    pad_x = 3
    pad_y = 2
    gap_x = 1
    line_h = 5
    gap_y = 2
    text_w = max((_line_width(l, gap_x) for l in lines), default=1)
    text_h = len(lines) * line_h + max(0, len(lines) - 1) * gap_y

    bw = text_w + pad_x * 2 + 2  # +2 for 1px pixel border on each side
    bh = text_h + pad_y * 2 + 2
    tail_h = 4 if tail else 0
    w, h = bw, bh + tail_h

    g = [[clear for _ in range(w)] for _ in range(h)]

    # Draw stepped rounded retro bubble body
    for y in range(bh):
        for x in range(w):
            # Cut 2x2 stepped corners
            if (x == 0 and y in (0, 1, bh - 2, bh - 1)) or (x == w - 1 and y in (0, 1, bh - 2, bh - 1)):
                continue
            if (x == 1 and y in (0, bh - 1)) or (x == w - 2 and y in (0, bh - 1)):
                continue
            # Outer pixel border
            is_edge = (
                x == 0 or x == w - 1 or y == 0 or y == bh - 1
                or (x == 1 and y in (1, bh - 2)) or (x == w - 2 and y in (1, bh - 2))
            )
            if is_edge:
                if y == 0 or (x == 0 and y < bh // 2):
                    g[y][x] = hi_c
                else:
                    g[y][x] = bor_c
            else:
                g[y][x] = fill_c
                # Cute dithered checkerboard corner shading (just like reference image!)
                if x >= w - 9 and y <= 6 and ((x + y) % 2 == 0):
                    if (w - 1 - x) + y <= 7:
                        g[y][x] = hi_c
                elif x <= 8 and y >= bh - 7 and ((x + y) % 2 == 0):
                    if x + (bh - 1 - y) <= 7:
                        g[y][x] = bor_c

    # Crisp bottom-left/center retro stepped tail
    if tail:
        tx = max(6, w // 2 - 2)
        g[bh - 1][tx] = fill_c
        g[bh - 1][tx + 1] = fill_c
        g[bh - 1][tx + 2] = fill_c
        g[bh][tx - 1] = bor_c
        g[bh][tx] = fill_c
        g[bh][tx + 1] = fill_c
        g[bh][tx + 2] = bor_c
        g[bh + 1][tx - 2] = bor_c
        g[bh + 1][tx - 1] = fill_c
        g[bh + 1][tx] = bor_c
        g[bh + 2][tx - 3] = bor_c
        g[bh + 2][tx - 2] = fill_c
        g[bh + 2][tx - 1] = bor_c
        g[bh + 3][tx - 3] = bor_c
        g[bh + 3][tx - 2] = bor_c

    # Render centered proportional 5x5 bitmap pixel text
    start_y = 1 + pad_y
    for li, line in enumerate(lines):
        lw = _line_width(line, gap_x)
        cur_x = (bw - lw) // 2
        ly = start_y + li * (line_h + gap_y)
        for ch in line:
            gc = _glyph_cols(ch)
            if isinstance(gc, int):
                cur_x += gc + gap_x
                continue
            c0, c1 = gc[0], gc[-1]
            pat = FONT_5X5.get(ch, FONT_5X5[" "])
            for ry, prow in enumerate(pat):
                for rx in range(c0, c1 + 1):
                    if prow[rx] == "X":
                        g[ly + ry][cur_x + (rx - c0)] = txt_c
            cur_x += (c1 - c0 + 1) + gap_x

    return _encode_png(g, w, h, scale)
