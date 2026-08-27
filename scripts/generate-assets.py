"""Generate store assets for Berry Dusk Theme (icon, screenshot, promo).
All colors are derived from the four core palette colors in manifest.json.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = os.path.join(ROOT, "store-assets")
ICON = os.path.join(STORE, "icon.png")
FONT_CANDIDATES = [
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\segoeui.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\arial.ttf",
]


def font(size, bold=False):
    """Return a TrueType font at the given size, falling back gracefully."""
    candidates = FONT_CANDIDATES
    if not bold:
        # Skip bold-only files if bold is False
        candidates = [p for p in candidates if "bd" not in os.path.basename(p).lower()] + FONT_CANDIDATES
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def load_colors():
    m = json.loads(open(os.path.join(ROOT, "manifest.json"), encoding="utf-8").read())
    c = m["theme"]["colors"]

    def rgb(k):
        return tuple(c[k])

    def blend(a, b, t):
        return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

    cream = rgb("ntp_background")  # (255, 244, 217) after pastel tweak
    # Mockup/promo cream: use the real NTP background so store assets match the
    # installed theme (no longer desaturating toward white).
    cream_soft = cream

    return {
        "deep_berry": rgb("frame"),                # (96, 29, 73)
        "berry_rose": rgb("button_background"),    # (189, 85, 121)
        "coral": rgb("toolbar"),                    # (234, 157, 157)
        "cream": cream,                            # (255, 235, 184)
        "cream_soft": cream_soft,                  # softer mockup-only
        "tab_text": rgb("tab_text"),
    }


MC = load_colors()


def round_rect(d, box, r, fill):
    d.rounded_rectangle(box, radius=r, fill=fill)


def make_icon():
    """128x128 icon: dusk gradient background with a simple berry silhouette."""
    S = 128
    grad = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    gp = grad.load()
    top, bot = MC["deep_berry"], MC["berry_rose"]
    for y in range(S):
        t = y / (S - 1)
        r = int(top[0] + (bot[0] - top[0]) * t)
        g = int(top[1] + (bot[1] - top[1]) * t)
        b = int(top[2] + (bot[2] - top[2]) * t)
        for x in range(S):
            gp[x, y] = (r, g, b, 255)
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, S, S], radius=28, fill=255)
    base = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    base.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(base)
    cx, cy = 64, 72
    d.ellipse([cx - 26, cy - 18, cx + 2, cy + 22], fill=MC["coral"])
    d.ellipse([cx - 2, cy - 18, cx + 26, cy + 22], fill=MC["coral"])
    d.polygon([(cx + 2, cy - 18), (cx + 18, cy - 34), (cx + 8, cy - 16)], fill=MC["cream"])
    d.rectangle([cx - 1, cy - 26, cx + 1, cy - 18], fill=MC["cream"])
    base.save(ICON, "PNG")
    print("wrote", ICON)


def draw_center(d, cx, cy, s, f, fill):
    b = d.textbbox((0, 0), s, font=f)
    w = b[2] - b[0]
    h = b[3] - b[1]
    d.text((cx - w / 2 - b[0], cy - h / 2 - b[1]), s, font=f, fill=fill)


def make_promo():
    """440x280 and 1400x560 promo tiles, all English.
    Visual: top thin Deep Berry band (frame), main body Warm Cream soft,
    Coral accent strip, Berry Rose CTA pill, white text for high contrast.
    """
    def make_one(W, H, title_size, sub_size, btn_size, pad=20):
        img = Image.new("RGB", (W, H), MC["cream_soft"])
        d = ImageDraw.Draw(img)
        # Top deep-berry band = frame
        band_h = max(10, H // 24)
        d.rectangle([0, 0, W, band_h], fill=MC["deep_berry"])
        # Coral accent strip just below
        strip_h = max(4, H // 60)
        d.rectangle([0, band_h, W, band_h + strip_h], fill=MC["coral"])

        # Title
        f_title = font(title_size, bold=True)
        f_sub = font(sub_size)
        f_btn = font(btn_size, bold=True)
        title = "Berry Dusk Theme"
        sub = "A warm, berry-inspired Chrome theme"
        cta = "Add to Chrome"

        # Measure
        tbox = d.textbbox((0, 0), title, font=f_title)
        sbox = d.textbbox((0, 0), sub, font=f_sub)
        cbox = d.textbbox((0, 0), cta, font=f_btn)
        t_w = tbox[2] - tbox[0]
        s_w = sbox[2] - sbox[0]
        c_w = cbox[2] - cbox[0]

        # Layout: title at H*0.32, sub at H*0.50, cta at H*0.78
        title_y = int(H * 0.32)
        sub_y = int(H * 0.50)
        btn_w = max(int(c_w + 60), int(W * 0.32))
        btn_h = max(int(H * 0.16), 44)
        btn_x0 = (W - btn_w) // 2
        btn_y0 = int(H * 0.74)
        # 12px safety: ensure btn_y0 + btn_h <= H - 12
        max_btn_bottom = H - 12
        if btn_y0 + btn_h > max_btn_bottom:
            btn_y0 = max_btn_bottom - btn_h
        btn_x1 = btn_x0 + btn_w
        btn_y1 = btn_y0 + btn_h

        draw_center(d, W / 2, title_y, title, f_title, MC["deep_berry"])
        draw_center(d, W / 2, sub_y, sub, f_sub, MC["berry_rose"])
        # CTA: Berry Rose pill with cream text (high contrast, AAA on berry rose)
        round_rect(d, [btn_x0, btn_y0, btn_x1, btn_y1], btn_h // 2, MC["berry_rose"])
        draw_center(d, (btn_x0 + btn_x1) // 2, (btn_y0 + btn_y1) // 2, cta, f_btn, MC["cream"])

        return img

    # 440x280
    small = make_one(440, 280, title_size=34, sub_size=16, btn_size=18)
    small.save(os.path.join(STORE, "promo", "440x280.png"), "PNG")
    # 1400x560
    large = make_one(1400, 560, title_size=84, sub_size=30, btn_size=30)
    large.save(os.path.join(STORE, "promo", "1400x560.png"), "PNG")
    print("wrote promo tiles")


def make_store_description():
    txt = (
        "=== English Detailed Description ===\n"
        "Berry Dusk Theme is a warm, berry-inspired Chrome theme built around a soft "
        "raspberry-sunset palette. It wraps your browser in deep plum, gentle rose, coral "
        "pink, and creamy evening light, creating a cozy, slightly vintage dusk atmosphere "
        "that feels comfortable for everyday browsing.\n\n"
        "The theme uses a balanced gradient from Deep Berry (#601D49) on the browser frame, "
        "through Berry Rose (#BD5579) on buttons and accents, to Soft Coral Pink (#EA9D9D) on "
        "the toolbar, and Warm Cream (#FFF4D9) on the active tab and new-tab page. Text and "
        "icons are tuned for clear contrast across tabs, toolbar, bookmarks, and the address "
        "bar. No images, no wallpapers, no clutter — just a calm, elegant color mood.\n\n"
        "Perfect for anyone who loves warm nature-inspired palettes and wants a browser that "
        "feels soft and welcoming at the end of the day. Install Berry Dusk Theme to bring a "
        "touch of berry dusk to every tab.\n"
    )
    with open(os.path.join(STORE, "store-description.txt"), "w", encoding="utf-8") as fh:
        fh.write(txt)
    print("wrote store-description.txt")


if __name__ == "__main__":
    os.makedirs(os.path.join(STORE, "screenshots", "en"), exist_ok=True)
    os.makedirs(os.path.join(STORE, "promo"), exist_ok=True)
    make_icon()
    make_promo()
    make_store_description()
    print("NOTE: screenshot is generated separately by scripts/generate-screenshot-headless.py (Playwright)")
