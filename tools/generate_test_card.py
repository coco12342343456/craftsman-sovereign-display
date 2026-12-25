"""Generate exact 1280x720 native Test Card & A/B Demo PNGs for 1-LCD Android Projector.

Zero external dependencies (pure Python stdlib: struct + zlib + math).
MIT License — Copyright (c) 2026 jk / jksakkiw (Team Craftsman)
"""
import math
import os
import struct
import zlib

W, H = 1280, 720

# Minimal 5x7 crisp bitmap font for uppercase ASCII + digits + symbols
FONT_5X7 = {
    ' ': [0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00],
    '-': [0x00, 0x00, 0x00, 0x1F, 0x00, 0x00, 0x00],
    ':': [0x00, 0x04, 0x04, 0x00, 0x04, 0x04, 0x00],
    '/': [0x01, 0x02, 0x02, 0x04, 0x08, 0x08, 0x10],
    '+': [0x00, 0x04, 0x04, 0x1F, 0x04, 0x04, 0x00],
    '(': [0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02],
    ')': [0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08],
    '.': [0x00, 0x00, 0x00, 0x00, 0x00, 0x06, 0x06],
    '|': [0x04, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04],
    '=': [0x00, 0x00, 0x1F, 0x00, 0x1F, 0x00, 0x00],
    '%': [0x19, 0x19, 0x02, 0x04, 0x08, 0x13, 0x13],
    '0': [0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E],
    '1': [0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E],
    '2': [0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F],
    '3': [0x1F, 0x02, 0x04, 0x02, 0x01, 0x11, 0x0E],
    '4': [0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02],
    '5': [0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E],
    '6': [0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E],
    '7': [0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08],
    '8': [0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E],
    '9': [0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C],
    'A': [0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11],
    'B': [0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E],
    'C': [0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E],
    'D': [0x1C, 0x12, 0x11, 0x11, 0x11, 0x12, 0x1C],
    'E': [0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F],
    'F': [0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10],
    'G': [0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F],
    'H': [0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11],
    'I': [0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E],
    'J': [0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C],
    'K': [0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11],
    'L': [0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F],
    'M': [0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11],
    'N': [0x11, 0x11, 0x19, 0x15, 0x13, 0x11, 0x11],
    'O': [0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E],
    'P': [0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10],
    'Q': [0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D],
    'R': [0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11],
    'S': [0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E],
    'T': [0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04],
    'U': [0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E],
    'V': [0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04],
    'W': [0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11],
    'X': [0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11],
    'Y': [0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04],
    'Z': [0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F],
}

BAYER4 = (
    ( 0,  8,  2, 10),
    (12,  4, 14,  6),
    ( 3, 11,  1,  9),
    (15,  7, 13,  5),
)


def write_png(path: str, width: int, height: int, buf: bytearray) -> None:
    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    raw = bytearray()
    stride = width * 3
    for y in range(height):
        raw.append(0)  # filter type 0 (None)
        row_start = y * stride
        raw.extend(buf[row_start : row_start + stride])

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(bytes(raw), level=6))
        + chunk(b"IEND", b"")
    )
    with open(path, "wb") as f:
        f.write(png)


def set_px(buf: bytearray, x: int, y: int, r: int, g: int, b: int) -> None:
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i] = r
        buf[i + 1] = g
        buf[i + 2] = b


def fill_rect(buf: bytearray, x0: int, y0: int, w: int, h: int, rgb: tuple[int, int, int]) -> None:
    r, g, b = rgb
    x1 = min(W, x0 + w)
    y1 = min(H, y0 + h)
    x0 = max(0, x0)
    y0 = max(0, y0)
    row = bytes((r, g, b)) * (x1 - x0)
    for y in range(y0, y1):
        i = (y * W + x0) * 3
        buf[i : i + len(row)] = row


def draw_text(buf: bytearray, x: int, y: int, text: str, rgb=(240, 240, 240), scale=2) -> None:
    cx = x
    for ch in text.upper():
        glyph = FONT_5X7.get(ch, FONT_5X7[' '])
        for gy, bits in enumerate(glyph):
            for gx in range(5):
                if bits & (1 << (4 - gx)):
                    fill_rect(buf, cx + gx * scale, y + gy * scale, scale, scale, rgb)
        cx += 6 * scale


def bayer_dither_6bit(val01: float, x: int, y: int) -> int:
    d = (BAYER4[y & 3][x & 3] + 0.5) / 16.0 - 0.5
    q = math.floor(max(0.0, min(63.0, val01 * 63.0 + d + 0.5)))
    return int(round(q * 255.0 / 63.0))


def build_calibration_card(out_path: str) -> None:
    buf = bytearray(W * H * 3)
    fill_rect(buf, 0, 0, W, H, (12, 14, 18))

    # Outer 1-pixel cyan border (proves 0% overscan / 1:1 native 1280x720)
    fill_rect(buf, 0, 0, W, 1, (0, 220, 255))
    fill_rect(buf, 0, H - 1, W, 1, (0, 220, 255))
    fill_rect(buf, 0, 0, 1, H, (0, 220, 255))
    fill_rect(buf, W - 1, 0, 1, H, (0, 220, 255))

    draw_text(buf, 28, 18, "CRAFTSMAN 1-LCD PROJECTOR - NATIVE 1280X720 6-BIT TEST CARD", (0, 230, 255), scale=2)
    draw_text(buf, 28, 42, "SET KEYSTONE=0 + ZOOM=100% UNTIL 1PX GRIDS HAVE ZERO MOIRE", (200, 210, 220), scale=1)

    # 1) Corner & Center 1:1 pixel checkerboard + 1px lines (exposes keystone blur / focus)
    for (bx, by, label) in [(28, 66, "1PX CHECK"), (180, 66, "1PX VERT"), (332, 66, "1PX HORIZ")]:
        draw_text(buf, bx, by, label, (255, 220, 90), scale=1)
        gy0 = by + 14
        for dy in range(72):
            for dx in range(128):
                x, y = bx + dx, gy0 + dy
                if label == "1PX CHECK":
                    v = 255 if ((x + y) & 1) == 0 else 0
                elif label == "1PX VERT":
                    v = 255 if (x & 1) == 0 else 0
                else:
                    v = 255 if (y & 1) == 0 else 0
                set_px(buf, x, y, v, v, v)

    # Corner focus bullseyes (top-right, bottom-left, bottom-right)
    for (cx, cy) in [(1190, 92), (82, 640), (1190, 640)]:
        for r in range(8, 56, 8):
            for a_deg in range(0, 360, 1):
                rad = math.radians(a_deg)
                set_px(buf, int(cx + r * math.cos(rad)), int(cy + r * math.sin(rad)), 235, 235, 235)
        fill_rect(buf, cx - 56, cy, 113, 1, (0, 220, 255))
        fill_rect(buf, cx, cy - 56, 1, 113, (0, 220, 255))

    # Fine text readability ladder (center-top-right)
    draw_text(buf, 490, 66, "OPTICAL FOCUS + SHARPNESS LADDER", (255, 220, 90), scale=1)
    draw_text(buf, 490, 84, "SCALE 3: CRAFTSMAN 6-BIT 1280X720", (255, 255, 255), scale=3)
    draw_text(buf, 490, 114, "SCALE 2: 0123456789 ABCDEFGHIJKLMNOPQRSTUVWXYZ", (245, 245, 245), scale=2)
    draw_text(buf, 490, 138, "SCALE 1: 1PX TEXT TEST - READABLE = SHARP LENS + 1:1 MAPPING", (235, 235, 235), scale=1)

    # 2) Three-Band 6-bit vs 8-bit Gradient Ramp (Dark-to-Mid 0..128 where banding & FRC show most!)
    rx0, rw = 28, 1224
    draw_text(buf, rx0, 174, "BAND A: 8-BIT SMOOTH RAMP (0..128) - WATCH FOR FRC SHIMMER OR BANDING", (180, 220, 255), scale=1)
    for y in range(190, 254):
        for dx in range(rw):
            v8 = int(round((dx / (rw - 1)) * 128.0))
            set_px(buf, rx0 + dx, y, v8, v8, v8)

    draw_text(buf, rx0, 266, "BAND B: RAW 6-BIT TRUNCATED (NO DITHER) - CLEAR 32 HARD STEPS", (255, 160, 140), scale=1)
    for y in range(282, 346):
        for dx in range(rw):
            val01 = (dx / (rw - 1)) * (128.0 / 255.0)
            q6 = int(val01 * 63.0)
            v = int(round(q6 * 255.0 / 63.0))
            set_px(buf, rx0 + dx, y, v, v, v)

    draw_text(buf, rx0, 358, "BAND C: CRAFTSMAN 6-BIT + 4X4 BAYER DITHER - ZERO FRC + SMOOTH GRADIENT", (120, 255, 160), scale=1)
    for y in range(374, 438):
        for dx in range(rw):
            val01 = (dx / (rw - 1)) * (128.0 / 255.0)
            v = bayer_dither_6bit(val01, rx0 + dx, y)
            set_px(buf, rx0 + dx, y, v, v, v)

    # 3) Single-LCD Black-Crush Calibration Steps (exact 6-bit levels 0..12/63)
    draw_text(buf, rx0, 456, "SHADOW BLACK-CRUSH CHECK (EXACT 6-BIT LEVELS 0/63 .. 14/63)", (255, 220, 90), scale=1)
    box_w = 78
    for k in range(15):
        bx = rx0 + k * (box_w + 3)
        v = int(round(k * 255.0 / 63.0))
        fill_rect(buf, bx, 474, box_w, 72, (v, v, v))
        # thin dark outline so boxes stay distinguishable
        fill_rect(buf, bx, 474, box_w, 1, (45, 50, 60))
        fill_rect(buf, bx, 545, box_w, 1, (45, 50, 60))
        draw_text(buf, bx + 6, 552, f"{k}/63", (180, 190, 200), scale=1)
        draw_text(buf, bx + 6, 564, f"V{v}", (130, 145, 160), scale=1)

    # 4) Color 6-bit Bayer ramps (R, G, B)
    draw_text(buf, 175, 594, "RGB 6-BIT + BAYER 4X4 CHROMA STABILITY TEST", (200, 210, 220), scale=1)
    cw = 930
    for row_idx, mask in enumerate([(1, 0, 0), (0, 1, 0), (0, 0, 1)]):
        y0 = 610 + row_idx * 28
        for y in range(y0, y0 + 22):
            for dx in range(cw):
                val01 = dx / (cw - 1)
                v = bayer_dither_6bit(val01, 175 + dx, y)
                set_px(buf, 175 + dx, y, v * mask[0], v * mask[1], v * mask[2])

    write_png(out_path, W, H, buf)


def build_ab_sharpness_demo(out_path: str) -> None:
    """Create a realistic slightly soft synthetic scene (simulating 1080p->720p + lens blur)
    and apply the EXACT Craftsman 6-bit + Luma CAS + Shadow Lift + Bayer 4x4 pipeline to the right half!
    """
    # Step 1: Render crisp high-detail synthetic architectural + dark shadow + texture scene
    src = [[(0.0, 0.0, 0.0) for _ in range(W)] for _ in range(H)]
    for y in range(H):
        fy = y / float(H)
        for x in range(W):
            fx = x / float(W)
            # Dark moody gradient sky/wall with subtle warm lamp glow
            dx = fx - 0.5
            dy = fy - 0.42
            glow = math.exp(-(dx * dx * 6.0 + dy * dy * 10.0))
            base_r = 0.03 + 0.30 * glow + 0.06 * (1.0 - fy)
            base_g = 0.035 + 0.22 * glow + 0.08 * (1.0 - fy)
            base_b = 0.055 + 0.14 * glow + 0.16 * (1.0 - fy)

            # Fine geometric architectural brick/grid + radial detail
            if 120 <= y <= 620:
                # Vertical flutes & fine lines
                wave = 0.5 + 0.5 * math.sin(x * 0.42) * math.cos(y * 0.28)
                fine = 0.5 + 0.5 * math.sin((x + y * 0.5) * 0.85)
                panel = 0.10 * wave + 0.06 * fine
                # Crisp dark window grid (tests shadow separation + edge sharpness)
                if (x % 48) < 3 or (y % 36) < 2:
                    panel -= 0.14
                base_r += panel
                base_g += panel * 0.95
                base_b += panel * 0.90

            # Concentric resolution rings centered on each half so both halves get identical subject!
            cx = 320.0 if x < 640 else 960.0
            dist = math.hypot(x - cx, y - 360.0)
            if 40.0 < dist < 190.0:
                ring = 0.5 + 0.5 * math.sin(dist * 0.62)
                base_r = base_r * 0.45 + ring * 0.48
                base_g = base_g * 0.45 + ring * 0.44
                base_b = base_b * 0.45 + ring * 0.38

            src[y][x] = (
                max(0.0, min(1.0, base_r)),
                max(0.0, min(1.0, base_g)),
                max(0.0, min(1.0, base_b)),
            )

    # Step 2: Simulate mild bilinear downscale softness (3x3 tent blur) equally on BOTH halves
    soft = [[(0.0, 0.0, 0.0) for _ in range(W)] for _ in range(H)]
    for y in range(H):
        ym = max(0, y - 1)
        yp = min(H - 1, y + 1)
        row_m, row_0, row_p = src[ym], src[y], src[yp]
        out_row = soft[y]
        for x in range(W):
            xm = max(0, x - 1)
            xp = min(W - 1, x + 1)
            c = row_0[x]
            n = row_m[x]
            s = row_p[x]
            w = row_0[xm]
            e = row_0[xp]
            out_row[x] = (
                (c[0] * 4.0 + n[0] + s[0] + w[0] + e[0]) * 0.125,
                (c[1] * 4.0 + n[1] + s[1] + w[1] + e[1]) * 0.125,
                (c[2] * 4.0 + n[2] + s[2] + w[2] + e[2]) * 0.125,
            )

    # Step 3: Left = soft 8-bit original | Right = EXACT Craftsman 6-bit + Luma CAS + Bayer 4x4
    buf = bytearray(W * H * 3)
    SHARPEN = 0.65
    OVERSHOOT = 0.04
    SHADOW_LIFT = 0.035
    MID_CONTRAST = 0.10
    peak = -1.0 / (8.0 + (5.0 - 8.0) * SHARPEN)

    def luma(c):
        return c[0] * 0.2126 + c[1] * 0.7152 + c[2] * 0.0722

    for y in range(H):
        ym = max(0, y - 1)
        yp = min(H - 1, y + 1)
        for x in range(W):
            if abs(x - 640) <= 1:
                set_px(buf, x, y, 0, 220, 255)
                continue
            c = soft[y][x]
            if x < 640:
                set_px(
                    buf, x, y,
                    int(round(c[0] * 255.0)),
                    int(round(c[1] * 255.0)),
                    int(round(c[2] * 255.0)),
                )
            else:
                n = soft[ym][x]
                s = soft[yp][x]
                w = soft[y][max(0, x - 1)]
                e = soft[y][min(W - 1, x + 1)]
                yc, yn, ys, yw, ye = luma(c), luma(n), luma(s), luma(w), luma(e)
                mn = min(yc, yn, ys, yw, ye)
                mx = max(yc, yn, ys, yw, ye)
                amp = math.sqrt(max(0.0, min(1.0, min(mn, 1.0 - mx) / max(mx, 1e-4))))
                wt = amp * peak
                y_sharp = (yc + wt * (yn + ys + yw + ye)) / (1.0 + 4.0 * wt)
                y_sharp = max(mn - OVERSHOOT, min(mx + OVERSHOOT, y_sharp))
                dy = y_sharp - yc

                out_c = []
                for ch in c:
                    v = max(0.0, min(1.0, ch + dy))
                    inv = 1.0 - v
                    lifted = max(0.0, min(1.0, v + (SHADOW_LIFT * 6.75) * v * inv * inv * inv))
                    sc = lifted * lifted * (3.0 - 2.0 * lifted)
                    curved = lifted + (sc - lifted) * MID_CONTRAST
                    out_c.append(bayer_dither_6bit(curved, x, y))
                set_px(buf, x, y, out_c[0], out_c[1], out_c[2])

    # Crisp header banners
    fill_rect(buf, 0, 0, 638, 48, (15, 18, 24))
    fill_rect(buf, 642, 0, 638, 48, (12, 26, 20))
    draw_text(buf, 24, 16, "LEFT: STANDARD SOFT 8-BIT", (255, 160, 140), scale=2)
    draw_text(buf, 666, 16, "RIGHT: CRAFTSMAN 6-BIT + CAS + BAYER", (120, 255, 160), scale=2)

    write_png(out_path, W, H, buf)


if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    p1 = os.path.join(base, "projector_test_card_native720p.png")
    p2 = os.path.join(base, "projector_ab_demo_720p.png")
    build_calibration_card(p1)
    build_ab_sharpness_demo(p2)
    print(f"OK: {p1} ({os.path.getsize(p1)} bytes)")
    print(f"OK: {p2} ({os.path.getsize(p2)} bytes)")
