# Effect pictures for particles, rings and marks (draft). Run: python gen_fx.py
# Writes transparent PNGs next to this file. Colours and shapes are placeholders: change the hex values,
# keep the ideas (dark underside on a pale puff, grey outer edge on white shapes so any tint stays visible).
# Upload the results as Image assets.
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.dirname(os.path.abspath(__file__))
SS = 2  # supersample

def save(arr, name):
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    Image.fromarray(arr, "RGBA").save(os.path.join(OUT, name))

def hexc(h): return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32)
def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def grid(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return x + 0.5, y + 0.5

# ---- fx_puff 256: lumpy cloud, top 55% white, middle C9D9FA, bottom third 7F9BD8, 6 px soft edge.
#      The darker underside is what keeps a pale puff visible on a pale ground.
def puff(N=256):
    rng = np.random.default_rng(3)
    x, y = grid(N, N)
    sdf = np.full((N, N), -1e9, np.float32)
    c = N / 2
    lumps = [(c, c, N * 0.30)]
    for i in range(9):
        a = i / 9 * 2 * math.pi + rng.uniform(-.2, .2)
        r = N * rng.uniform(.17, .22)
        lumps.append((c + math.cos(a) * N * .20, c + math.sin(a) * N * .18, r))
    for lx, ly, r in lumps:
        sdf = np.maximum(sdf, r - np.hypot(x - lx, y - ly))
    alpha = smooth(-3, 3, sdf)  # 6 px soft edge
    t = (y - N * 0.18) / (N * 0.64)  # 0 top .. 1 bottom of the cloud
    top, mid, bot = hexc("FFFFFF"), hexc("C9D9FA"), hexc("7F9BD8")
    col = np.zeros((N, N, 3), np.float32)
    w1 = smooth(0.40, 0.60, t)[..., None]; w2 = smooth(0.62, 0.82, t)[..., None]
    col = top * (1 - w1) + mid * w1
    col = col * (1 - w2) + bot * w2
    out = np.dstack([col, alpha * 255]); save(out, "fx_puff.png")

# ---- fx_ring 512: outer radius 48%, 5% thick, outer edge 40% grey
def ring(N=512):
    x, y = grid(N, N); r = np.hypot(x - N / 2, y - N / 2) / N
    ro, ri = 0.48, 0.43
    a = smooth(ri - 0.004, ri + 0.004, r) * (1 - smooth(ro - 0.004, ro, r))
    edge = smooth(ro - 0.02, ro, r)[..., None]  # outer rim greyed to 40% grey
    col = np.ones((N, N, 3), np.float32) * 255 * (1 - edge) + 102 * edge
    save(np.dstack([col, a * 255]), "fx_ring.png")

# ---- fx_disc 256: solid edge 4% thick, inside 35% opaque
def disc(N=256):
    x, y = grid(N, N); r = np.hypot(x - N / 2, y - N / 2) / N
    inside = 1 - smooth(0.496, 0.5, r)
    edge = smooth(0.46, 0.465, r)
    a = inside * (0.35 + 0.65 * edge)
    save(np.dstack([np.full((N, N, 3), 255, np.float32), a * 255]), "fx_disc.png")

# ---- fx_star 128: four-pointed star, 6 px 40% grey edge
def star(N=128):
    x, y = grid(N, N); dx, dy = (x - N / 2) / (N / 2), (y - N / 2) / (N / 2)
    # astroid-like: |x|^(2/3)+|y|^(2/3) <= 1 ... use p=0.7
    d = (np.abs(dx) ** 0.6 + np.abs(dy) ** 0.6) ** (1 / 0.6)
    inside = 1 - smooth(0.96, 1.0, d)
    core = 1 - smooth(1 - 12 / (N / 2) * 0.5, 1 - 12 / (N / 2) * 0.5 + 0.03, d)  # white core, ~6 px grey rim
    col = np.ones((N, N, 3), np.float32) * (102 + (255 - 102) * core[..., None])
    save(np.dstack([col, inside * 255]), "fx_star.png")

# ---- fx_petal 128: white teardrop, same edge
def petal(N=128):
    x, y = grid(N, N); u, v = (x - N / 2) / (N / 2), (y - N / 2) / (N / 2)  # tip at top (v=-1)
    # width profile: wide at bottom, point at the top
    t = (v + 0.85) / 1.7  # 0 tip .. 1 bottom
    half = 0.62 * np.sin(np.clip(t, 0, 1) ** 0.8 * math.pi * 0.5 + 0.0) * np.where(t < 1, 1, 0)
    half = np.where(t > 0.85, 0.62 * np.sqrt(np.clip(1 - ((t - 0.85) / 0.15) ** 2, 0, 1)), half)
    d = np.abs(u) - half
    inside = (1 - smooth(-0.01, 0.01, d)) * ((t >= 0) & (t <= 1))
    core = (1 - smooth(-0.10, -0.08, d)) * ((t > 0.06) & (t < 0.94))
    col = np.ones((N, N, 3), np.float32) * (102 + (255 - 102) * core[..., None])
    save(np.dstack([col, inside * 255]), "fx_petal.png")

# ---- fx_crack 512: 5 arms, 2B3F7A, 10 px tapering to 2
def crack(N=512):
    S = N * 2; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    rng = np.random.default_rng(11); c = S / 2; col = (0x2B, 0x3F, 0x7A, 255)
    def arm(a0, length, w0, depth):
        pts = [(c, c)]; a = a0; x, y = c, c; n = 9
        for i in range(n):
            a += rng.uniform(-.28, .28); step = length / n
            x += math.cos(a) * step; y += math.sin(a) * step; pts.append((x, y))
        for i in range(len(pts) - 1):
            w = max(2 * 2, w0 * 2 * (1 - i / n)) if True else 4
            d.line([pts[i], pts[i + 1]], fill=col, width=int(w))
            if depth and i in (3, 5) and rng.random() < .8:
                arm(a + rng.choice([-1, 1]) * rng.uniform(.5, .9), length * .35, w0 * .5, 0) if False else None
        return pts
    for k in range(5):
        a0 = k / 5 * 2 * math.pi + rng.uniform(-.2, .2)
        pts = arm(a0, S * 0.44, 10, 1)
        # a small branch halfway
        bx, by = pts[4]; ba = a0 + rng.choice([-1, 1]) * .7
        d.line([(bx, by), (bx + math.cos(ba) * S * .1, by + math.sin(ba) * S * .1)], fill=col, width=5)
    im = im.resize((N, N), Image.LANCZOS); im.save(os.path.join(OUT, "fx_crack.png"))

# ---- fx_eyes 512x256
def eyes(W=512, H=256):
    S = 2; im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for cx in (W * .28, W * .72):
        cx *= S; cy = H / 2 * S; r = 88 * S
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0x17, 0x17, 0x3A, 255))
        d.ellipse([cx - r * .15 - r * .1, cy - r * .55 - r * .1, cx + r * .45, cy + r * .0], fill=(255, 255, 255, 255)) if False else None
        hr = r * .30; hx, hy = cx - r * .30, cy - r * .35
        d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(255, 255, 255, 255))
        sr = r * .13; sx, sy = cx + r * .32, cy + r * .30
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 255, 255, 255))
    im.resize((W, H), Image.LANCZOS).save(os.path.join(OUT, "fx_eyes.png"))

# ---- fx_aurora 1024x512 (sky curtain for a Beam): tall soft curtains, repeat sideways, fade to nothing at top and lowest 15%
def aurora(W=1024, H=512):
    x, y = grid(W, H); u = x / W
    rng = np.random.default_rng(5)
    # periodic curtains: sum of sines with integer cycles so it tiles sideways
    f = np.zeros_like(u)
    for k, amp in ((3, 1.0), (5, .7), (8, .5), (13, .3)):
        f += amp * np.sin(2 * math.pi * (k * u + rng.uniform())) 
    f = (f - f.min()) / (f.max() - f.min())
    curtain = smooth(0.35, 0.8, f)
    # vertical streaks
    streak = 0.6 + 0.4 * np.sin(2 * math.pi * (23 * u + 0.15 * f))
    v = y / H  # 0 top .. 1 bottom
    fade_top = smooth(0.0, 0.55, v)           # nothing at the top
    fade_bot = 1 - smooth(0.85, 1.0, v)        # nothing over the lowest 15%
    a = curtain * (0.5 + 0.5 * streak) * fade_top * fade_bot
    save(np.dstack([np.full((H, W, 3), 255, np.float32), a * 255]), "fx_aurora.png")

if __name__ == "__main__":
    puff(); ring(); disc(); star(); petal(); crack(); eyes(); aurora(); print("done")
