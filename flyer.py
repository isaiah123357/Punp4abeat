"""Pump4ABeat flyer maker: draws on-brand event flyers as PNG images.

Everything is drawn from the exact text you give it, so dates, prices and names
are never misspelled. Brand colors, logo and fonts live at the top of this file.
"""
import io
import re
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ASSETS = Path(__file__).parent / "assets"
FONTS = ASSETS / "fonts"

BLACK, WHITE = (0, 0, 0), (255, 255, 255)
GOLD, GOLD_DARK = (233, 196, 106), (176, 132, 30)
RED, GRAY, PANEL, EDGE, INK = (226, 30, 54), (150, 150, 150), (18, 18, 18), (64, 56, 34), (20, 16, 6)

SIZES = {"Instagram post (square)": (1080, 1080), "Story (tall)": (1080, 1920)}

DEFAULTS = {
    "kicker": "#PUMP4ABEAT · CPR FOR EVERY COMMUNITY",
    "headline": "Save a life",
    "headline_gold": "One class at a time.",
    "date": "", "time": "", "location": "",
    "price": "", "price_note": "",
    "highlights": [],            # up to 3 short lines in the gold bar
    "chips_title": "WHAT YOU'LL LEARN",
    "chips": [],                 # up to 6 short tags
    "cta_label": "REGISTER ONLINE",
    "cta": "www.pump4abeat.com",
    "phone": "315-553-4500",
    "email": "inquiries@pump4abeat.com",
    "social": "@pump4abeat",
    "legal": "Kontinuity Healthiness & Wellness LLC • Nurse-led • AHA Authorized Training Site",
}


@lru_cache(maxsize=512)
def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Inter-{weight}.ttf"), int(size))


def clean(text):
    """Drop emoji and other characters the font can't draw; tidy spaces."""
    text = "".join(ch for ch in str(text or "") if ch.isprintable() and ord(ch) < 0x2190
                   or ch in "™®•·–—’‘“”…")
    return re.sub(r"\s+", " ", text).strip()


def width(text, f, tracking=0):
    return f.getlength(text) + tracking * max(len(text) - 1, 0)


def wrap(text, f, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and f.getlength(trial) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + ([cur] if cur else [])


def fit(text, weight, max_w, max_lines, size, min_size):
    """Largest font size at which the text fits the box; shortens with … as a last resort."""
    for s in range(int(size), int(min_size) - 1, -2):
        f = font(weight, s)
        lines = wrap(text, f, max_w)
        if len(lines) <= max_lines and all(f.getlength(ln) <= max_w for ln in lines):
            return f, lines
    f = font(weight, min_size)
    lines = wrap(text, f, max_w)[:max_lines]
    while lines and f.getlength(lines[-1] + "…") > max_w and len(lines[-1]) > 1:
        lines[-1] = lines[-1][:-1]
    if lines and " ".join(lines) != text:
        lines[-1] = lines[-1].rstrip() + "…"
    return f, lines


def fit_few(text, weight, max_w, max_lines, size, min_size):
    """Like fit(), but prefers fewer lines: shrinks a little before it wraps."""
    for n in range(1, max_lines):
        f, lines = fit(text, weight, max_w, n, size, max(min_size, size * 0.72))
        if " ".join(lines) == text:
            return f, lines
    return fit(text, weight, max_w, max_lines, size, min_size)


def draw_text(d, xy, text, f, fill, tracking=0, anchor="ls"):
    """Text with optional letter-spacing. xy is the left (or centre) point of the baseline."""
    x, y = xy
    if anchor == "ms":
        x -= width(text, f, tracking) / 2
    elif anchor == "rs":
        x -= width(text, f, tracking)
    if not tracking:
        d.text((x, y), text, font=f, fill=fill, anchor="ls")
        return
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill, anchor="ls")
        x += f.getlength(ch) + tracking


def gold_gradient(w, h):
    grad = Image.linear_gradient("L").rotate(90, expand=True).resize((w, h))   # left → right
    return Image.composite(Image.new("RGB", (w, h), GOLD_DARK), Image.new("RGB", (w, h), GOLD), grad)


def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
    return m


def heartbeat(img, x0, x1, y):
    """The red ECG line from the brand flyers, with a soft glow."""
    w, amp = x1 - x0, 26
    beat = [(0, 0), (.30, 0), (.36, -.25), (.42, 0), (.46, .35), (.50, -1), (.55, .8), (.60, 0),
            (.68, -.3), (.76, 0), (1, 0)]
    n = max(3, round(w / 240))
    pts = [(x0 + (i + px) * w / n, y + py * amp) for i in range(n) for px, py in beat]
    glow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).line(pts, fill=RED + (170,), width=9, joint="curve")
    img.paste(glow.filter(ImageFilter.GaussianBlur(7)), (0, 0), glow.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(img).line(pts, fill=(255, 70, 80), width=3, joint="curve")


@lru_cache(maxsize=4)
def logo(size):
    im = Image.open(ASSETS / "logo.png").convert("RGB")
    return im.resize((size, round(size * im.height / im.width)), Image.LANCZOS)


def render(spec, size=(1080, 1080)):
    """Draw one flyer. spec is a dict with the keys in DEFAULTS. Returns PNG bytes."""
    s = {**DEFAULTS, **{k: v for k, v in (spec or {}).items() if v is not None}}
    for k, v in list(s.items()):
        s[k] = [c for c in (clean(x) for x in v) if c] if isinstance(v, (list, tuple)) else clean(v)
    W, H = size
    tall = H > W * 1.3
    m = 64                                  # side margin
    top, bottom = (190, 200) if tall else (56, 44)   # stories keep clear of the app's buttons
    cw = W - 2 * m
    k0 = 1.22 if tall else 1.0              # stories get larger type
    img = Image.new("RGB", (W, H), BLACK)
    d = ImageDraw.Draw(img)
    def build(z):
        blocks = []                             # (height, draw(y))
        k = k0 * z

        # ── header: logo, kicker, two-colour headline ───────────────────
        head = s["headline"] + ("" if not s["headline"] or s["headline"][-1] in ".!?" else ".")
        if tall:
            lg = logo(round(250 * z))
            tw = cw
            hf, hl = fit(head, "ExtraBold", tw, 3, 118 * z, 46)
            gf, gl = fit_few(s["headline_gold"], "ExtraBold", tw, 3, hf.size, 40) if s["headline_gold"] else (hf, [])
            kf = font("Bold", 25)
            kh = 48 if s["kicker"] else 0
            hh = lg.height + 34 + kh + round(hf.size * 1.08) * len(hl) + round(gf.size * 1.08) * len(gl)

            def header(y):
                img.paste(lg, ((W - lg.width) // 2, y))
                y += lg.height + 34
                if s["kicker"]:
                    tr = 5 if width(s["kicker"], kf, 5) <= cw else 1
                    draw_text(d, (W / 2, y + 26), s["kicker"], kf, GOLD, tr, "ms")
                    y += kh
                y = headline(y, hf, hl, gf, gl, W / 2, "ms")
        else:
            lg = logo(round(190 * z))
            tx = m + lg.width + 34
            tw = W - m - tx
            hf, hl = fit(head, "ExtraBold", tw, 2, 86 * z, 36)
            gf, gl = fit_few(s["headline_gold"], "ExtraBold", tw, 2, hf.size, 30) if s["headline_gold"] else (hf, [])
            kf, _ = fit(s["kicker"], "Bold", tw - 4 * len(s["kicker"]), 1, 21, 13)
            kh = 40 if s["kicker"] else 0
            th = kh + round(hf.size * 1.08) * len(hl) + round(gf.size * 1.08) * len(gl)
            hh = max(lg.height, th)

            def header(y):
                img.paste(lg, (m, y + (hh - lg.height) // 2))
                ty = y + (hh - th) // 2
                if s["kicker"]:
                    draw_text(d, (tx, ty + 22), s["kicker"], kf, GOLD, 4)
                    ty += kh
                headline(ty, hf, hl, gf, gl, tx, "ls")

        def headline(y, hf, hl, gf, gl, x, anchor):
            for i, ln in enumerate(hl):
                base = y + round(hf.size * 0.84)
                if i == len(hl) - 1 and ln.endswith("."):          # the brand's red full stop
                    body = ln[:-1]
                    full = width(ln, hf)
                    left = x - full / 2 if anchor == "ms" else x
                    d.text((left, base), body, font=hf, fill=WHITE, anchor="ls")
                    d.text((left + hf.getlength(body), base), ".", font=hf, fill=RED, anchor="ls")
                else:
                    draw_text(d, (x, base), ln, hf, WHITE, 0, anchor)
                y += round(hf.size * 1.08)
            for ln in gl:
                draw_text(d, (x, y + round(gf.size * 0.84)), ln, gf, GOLD, 0, anchor)
                y += round(gf.size * 1.08)
            return y

        blocks.append((hh, header))
        blocks.append((round(60 * z), lambda y: heartbeat(img, m - 20, W - m + 20, y + round(30 * z))))

        # ── when and where ──────────────────────────────────────────────
        rows = []
        if s["date"]:
            rows.append((*fit_few(s["date"], "ExtraBold", cw - 30, 2, 62 * k, 30), WHITE))
        if s["time"]:
            rows.append((*fit(s["time"], "Bold", cw - 30, 1, 42 * k, 24), GOLD))
        if s["location"]:
            rows.append((*fit(s["location"], "SemiBold", cw - 30, 2, 34 * k, 22), (225, 225, 225)))
        if rows:
            dh = sum(round(f.size * 1.22) * len(lines) for f, lines, _ in rows) + 8 * (len(rows) - 1)

            def details(y):
                if not tall:
                    d.rounded_rectangle((m, y + 4, m + 7, y + dh - 2), 4, fill=GOLD)
                for f, lines, color in rows:
                    for ln in lines:
                        draw_text(d, (W / 2 if tall else m + 30, y + round(f.size * 0.92)), ln, f, color, 0,
                                  "ms" if tall else "ls")
                        y += round(f.size * 1.22)
                    y += 8
            blocks.append((dh, details))

        # ── price block and gold bar ────────────────────────────────────
        hi = s["highlights"][:3]
        if s["price"] or hi:
            bh = round(176 * k)
            pw = (round(cw * 0.32) if hi else cw) if s["price"] else 0

            def bar(y):
                panel = gold_gradient(cw, bh)
                pd = ImageDraw.Draw(panel)
                if pw:
                    pd.rectangle((0, 0, pw, bh), fill=RED)
                    note_f, note_l = fit(s["price_note"], "SemiBold", pw - 36, 2, 25 * k, 16) if s["price_note"] else (None, [])
                    nh = round(note_f.size * 1.2) * len(note_l) if note_l else 0
                    pf, pl = fit(s["price"], "ExtraBold", pw - 40, 1, bh - nh - 46, 34)
                    ph = round(pf.size * 0.74)
                    ty = (bh - ph - (nh + 12 if nh else 0)) // 2
                    draw_text(pd, (pw / 2, ty + ph), pl[0], pf, WHITE, 0, "ms")
                    ty += ph + 14
                    for ln in note_l:
                        draw_text(pd, (pw / 2, ty + round(note_f.size * 0.9)), ln, note_f, WHITE, 0, "ms")
                        ty += round(note_f.size * 1.2)
                if hi:
                    x0, rw = pw + 40, cw - pw - 76
                    fits = [fit(t, "Bold", rw - 30, 1, 33 * k, 18) for t in hi]
                    f = font("Bold", min(ft.size for ft, _ in fits))
                    step = round(f.size * 1.5)
                    ty = (bh - step * len(hi)) // 2
                    for t in hi:
                        ln = fit(t, "Bold", rw - 30, 1, f.size, f.size)[1][0]
                        cy = ty + step // 2
                        pd.ellipse((x0, cy - 6, x0 + 12, cy + 6), fill=INK)
                        pd.text((x0 + 30, cy), ln, font=f, fill=INK, anchor="lm")
                        ty += step
                img.paste(panel, (m, y), rounded_mask(cw, bh, 22))
            blocks.append((bh, bar))

        # ── chips ───────────────────────────────────────────────────────
        chips = s["chips"][:6]
        if chips:
            cols = 2 if tall or len(chips) in (2, 4) else 3
            gap, ch = 16, round(68 * k)
            chip_w = (cw - gap * (cols - 1)) // cols
            n_rows = -(-len(chips) // cols)
            title_h = 44 if s["chips_title"] else 0
            gh = title_h + n_rows * ch + (n_rows - 1) * gap
            fits = [fit(t, "Bold", chip_w - 40, 1, 28 * k, 15) for t in chips]
            cf = font("Bold", min(ft.size for ft, _ in fits))

            def grid(y):
                if s["chips_title"]:
                    draw_text(d, (m, y + 22), s["chips_title"], font("Bold", 21), GOLD, 5)
                    y += title_h
                for i, t in enumerate(chips):
                    x = m + (i % cols) * (chip_w + gap)
                    yy = y + (i // cols) * (ch + gap)
                    d.rounded_rectangle((x, yy, x + chip_w, yy + ch), 14, fill=PANEL, outline=EDGE, width=2)
                    d.ellipse((x + 20, yy + ch // 2 - 6, x + 32, yy + ch // 2 + 6), fill=RED)
                    ln = fit(t, "Bold", chip_w - 64, 1, cf.size, 13)
                    d.text((x + 46, yy + ch // 2), ln[1][0], font=ln[0], fill=WHITE, anchor="lm")
            blocks.append((gh, grid))

        # ── footer: how to register and contact ─────────────────────────
        contact = [c for c in (s["phone"], s["email"], s["social"]) if c]
        lf, ll = fit(s["legal"], "Regular", cw, 1, 18 * k, 12) if s["legal"] else (None, [])
        if tall:
            cf2, cl = fit(s["cta"], "ExtraBold", cw, 2, 74 * z, 30)
            fh = 3 + 40 + (40 if s["cta_label"] else 0) + round(cf2.size * 1.12) * len(cl) + 20 \
                + 46 * len(contact) + (34 if ll else 0)

            def footer(y):
                d.rectangle((m, y, W - m, y + 2), fill=GOLD)
                y += 43
                if s["cta_label"]:
                    draw_text(d, (W / 2, y + 20), s["cta_label"], font("Bold", 24), (215, 215, 215), 5, "ms")
                    y += 40
                for ln in cl:
                    draw_text(d, (W / 2, y + round(cf2.size * 0.86)), ln, cf2, GOLD, 0, "ms")
                    y += round(cf2.size * 1.12)
                y += 20
                for c in contact:
                    draw_text(d, (W / 2, y + 30), c, fit(c, "SemiBold", cw, 1, 32, 18)[0], WHITE, 0, "ms")
                    y += 46
                if ll:
                    draw_text(d, (W / 2, y + 26), ll[0], lf, GRAY, 0, "ms")
        else:
            label_f = font("Bold", 19)
            label_w = width(s["cta_label"], label_f, 4) + 30 if s["cta_label"] else 0
            cf2, cl = fit(s["cta"], "ExtraBold", cw - label_w, 1, 60 * z, 24)
            fh = 3 + 22 + round(cf2.size * 1.05) + (50 if contact else 0) + (30 if ll else 0)

            def footer(y):
                d.rectangle((m, y, W - m, y + 2), fill=GOLD)
                y += 25
                base = y + round(cf2.size * 0.82)
                if s["cta_label"]:
                    draw_text(d, (m, base - 6), s["cta_label"], label_f, (215, 215, 215), 4)
                draw_text(d, (W - m, base), cl[0], cf2, GOLD, 0, "rs")
                y += round(cf2.size * 1.05)
                if contact:
                    line = "     ".join(contact)
                    f = fit(line, "SemiBold", cw, 1, 27, 15)[0]
                    if len(contact) == 3:                       # left, centre, right like the print flyer
                        draw_text(d, (m, y + 34), contact[0], f, WHITE)
                        draw_text(d, (W / 2, y + 34), contact[1], f, WHITE, 0, "ms")
                        draw_text(d, (W - m, y + 34), contact[2], f, WHITE, 0, "rs")
                    else:
                        draw_text(d, (W / 2, y + 34), line, f, WHITE, 0, "ms")
                    y += 50
                if ll:
                    draw_text(d, (W / 2, y + 22), ll[0], lf, GRAY, 0, "ms")
        blocks.append((fh, footer))

        return blocks

    # ── shrink the type until everything fits; only then drop a block ──
    def spare(blocks):
        return H - top - bottom - sum(h for h, _ in blocks) - 20 * (len(blocks) - 1)

    for z in (1, .93, .86, .8, .74, .68, .62, .56):
        blocks = build(z)
        if spare(blocks) >= 0:
            break
    while spare(blocks) < 0 and len(blocks) > 3:
        blocks.pop(-2)
    free = H - top - bottom - sum(h for h, _ in blocks)
    gap = min(max(free / (len(blocks) - 1), 10), 120 if tall else 70)
    y = top + max((free - gap * (len(blocks) - 1)) / 2, 0)
    for i, (h, fn) in enumerate(blocks):
        if i == len(blocks) - 1 and not tall:
            y = max(y, H - bottom - h)                       # footer sits on the bottom edge
        fn(round(y))
        y += h + gap

    out = io.BytesIO()
    img.save(out, "PNG")
    return out.getvalue()
