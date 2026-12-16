"""lily.py - a lily blooms inside a web of thin connections"""
import numpy as np

from engine import Field, blit, pal, run, smooth

NICK = "@nam3surnam33 · 2026"
BPM = 72
PALETTE = [(255, 176, 64), (255, 84, 150), (186, 98, 255)]
PETAL = [(54, 4, 22), (186, 18, 66), (255, 58, 112), (255, 176, 204)]
GOLD, THREAD = (255, 198, 70), (255, 186, 216)
SIZE, ROT, TILT, OPENS = 300, -1.35, 0.86, 3.0         # the lily, and when it opens

ANG = np.radians(30 + 60 * np.arange(6))
NODES = [(0, 0)] + [(335 * np.cos(a), 322 * np.sin(a)) for a in ANG]
LINKS = [(0, k + 1, 0.3 + 0.25 * k) for k in range(6)] + \
        [(k + 1, (k + 1) % 6 + 1, 1.5 + 0.2 * k) for k in range(6)]
ARRIVE = [-0.1] + [LINKS[k][2] + 1.3 for k in range(6)]

R, C = np.mgrid[0:44, 0:90]
X, Y = (C + 0.5) * 8 - 360, (R + 0.5) * 16 - 352        # px from center
RHO = np.hypot(X, Y)
MOTE = np.random.default_rng(3).random((48, 4))


def beat(t):                                  # a soft kick every 60/BPM s
    return float(np.exp(-((t * BPM / 60) % 1) * 5))


def ease(x):                                  # smooth, with a little overshoot
    x = np.clip(x, 0, 1) - 1
    return 1 + 2.7 * x ** 3 + 1.7 * x ** 2


def lit(t, i):                                # a node ignites when a thread lands
    return float(smooth((t - ARRIVE[i]) / 0.6))


def petal(u, v, a, L, wid, curl, t, seed):
    s = u * np.cos(a) + v * np.sin(a)                      # along the tepal
    d = -u * np.sin(a) + v * np.cos(a)                     # across it
    l = np.clip(s / max(L, 1), 0, 1)
    d = d - curl * L * l ** 2                              # the tip sweeps aside
    w = wid * L * np.sin(np.pi * l ** 0.75) ** 1.25
    w = w * (1 + 0.09 * np.sin(l * 17 + seed + t * 0.8))   # wavy margin
    across = np.abs(d) / np.maximum(w, 1e-3)
    cover = np.clip((w - np.abs(d)) / 7, 0, 1) * (s > 0) * (s < L)
    spots = np.sin(s * 0.33 + d * 0.19 + seed) * np.sin(s * 0.14 - d * 0.31 + 2 * seed)
    lum = 0.58 + 0.36 * l ** 1.2 - 0.22 * np.exp(-(d / 7) ** 2)
    lum = lum * (0.88 + 0.12 * np.sin(seed * 2.3))
    lum = lum + 0.18 * smooth((across - 0.8) / 0.2)        # lit margin
    lum = lum - 0.34 * (spots > 0.4) * (1 - l) ** 0.4 * (across < 0.85)
    shade = np.clip((w * 1.15 - np.abs(d)) / 12, 0, 1) * (s > 0) * (s < L * 1.04)
    return cover, lum, l, shade


def lily(t):                                  # six tepals unfurl one by one
    x, rot = (t - OPENS) / 5.5, ROT + 0.05 * np.sin(t * 0.5)
    S = SIZE * (1 + 0.015 * beat(t)) * lit(t, 0)
    u = X * np.cos(rot) + Y * np.sin(rot)
    v = (-X * np.sin(rot) + Y * np.cos(rot)) / TILT        # seen at a tilt
    lum, pos, cov = (np.zeros((44, 90)) for _ in range(3))
    for j in (0, 2, 4, 1, 3, 5):                           # outer tepals first
        q = ease(x * 1.6 - 0.12 * j)
        a = np.radians(60 * j) + 0.12 * np.sin(t * 0.7 + j)
        c, lm, l, sh = petal(u, v, a, S * (1 - 0.12 * (j % 2)) * (0.14 + 0.86 * q),
                             (0.29 - 0.04 * (j % 2)) * (0.45 + 0.55 * q),
                             0.3 * q * np.sin(j * 2.1), t, j)
        lum = lum * (1 - 0.5 * sh * (j % 2)) * (1 - c) + lm * c
        pos = pos * (1 - c) + l * c
        cov = np.maximum(cov, c)
    throat = np.exp(-(np.hypot(u, v) / (0.14 * S + 1)) ** 2)
    return lum * (1 - 0.4 * throat), pos, cov, throat


def flowers(t):                               # shade, color and hairy margins
    lum, pos, cov, th = lily(t)
    col = pal(PETAL, pos * 0.8 + 0.2 * lum)
    col = col * (1 - 0.6 * th[..., None]) + np.array([0.85, 0.8, 0.25]) * 0.6 * th[..., None]
    near = np.maximum.reduce([np.roll(cov, s, a) for s in (-1, 1) for a in (0, 1)])
    fuzz = (near > 0.3) & (cov < 0.2) & (np.random.default_rng(int(t * 7)).random((44, 90)) > 0.55)
    lum = np.where(fuzz, 0.3, lum)
    return Field(lum, np.where(fuzz[..., None], pal(PETAL, 0.95), col))


def stamens(t):                               # six gold filaments with anthers
    rot, x = ROT + 0.05 * np.sin(t * 0.5), smooth((t - OPENS - 1.5) / 3.0)
    lum, ch, s = np.zeros((44, 90)), np.zeros((44, 90), int), np.linspace(0, 1, 36)
    for j in range(6):
        a = 2.9 + (j - 2.5) * 0.3 + 0.1 * np.sin(t * 1.1 + j)
        r = 0.5 * SIZE * x * (0.85 + 0.15 * (j % 2))
        bend = 0.2 * r * np.sin(np.pi * s)
        pu = np.cos(a) * r * s - np.sin(a) * bend
        pv = (np.sin(a) * r * s + np.cos(a) * bend) * TILT
        px = 360 + pu * np.cos(rot) - pv * np.sin(rot)
        py = 352 + pu * np.sin(rot) + pv * np.cos(rot)
        row = np.clip((py // 16).astype(int), 0, 43)
        col = np.clip((px // 8).astype(int), 0, 89)
        tip = s > 0.86                                     # the anther
        lum[row, col] = np.where(tip, 1.0, 0.55)
        ch[row, col] = np.where(tip, ord("@"), ord(":"))
    rgb = np.broadcast_to(np.array(GOLD) / 255, (44, 90, 3)).copy()
    return Field(lum * (x > 0.02), rgb, ch, calm=True)


def links(t):                                 # thin threads that find each other
    lum, ch = np.zeros((44, 90)), np.zeros((44, 90), int)
    fade = 1 - 0.78 * smooth((t - 7.0) / 4.0)                # they sink into the bloom
    for k, (a, b, t0) in enumerate(LINKS):
        g = smooth((t - t0) / 1.3)
        if g <= 0:
            continue
        P, Q = np.array(NODES[a], float), np.array(NODES[b], float)
        M = (P + Q) / 2 + np.array([-(Q - P)[1], (Q - P)[0]]) * 0.14 * (1 if k % 2 else -1)
        s = np.linspace(0, 1, 120)
        pts = ((1 - s) ** 2)[:, None] * P + (2 * (1 - s) * s)[:, None] * M + (s ** 2)[:, None] * Q
        m = max(int(g * 120), 2)
        pts, s = pts[:m], s[:m]
        row = np.clip(((pts[:, 1] + 352) // 16).astype(int), 0, 43)
        col = np.clip(((pts[:, 0] + 360) // 8).astype(int), 0, 89)
        gx, gy = np.gradient(pts[:, 0]), np.gradient(pts[:, 1])
        line = np.select([np.abs(gy) > 2.4 * np.abs(gx), np.abs(gx) > 2.4 * np.abs(gy), gx * gy > 0],
                         [ord("|"), ord("-"), ord("\\")], ord("/"))
        pulse = np.exp(-((s - (t * 0.35 + k * 0.17) % 1) / 0.04) ** 2) * (g >= 1)
        lum[row, col] = np.maximum(lum[row, col], (0.34 + 0.6 * pulse) * fade)
        ch[row, col] = line
        if g < 1:                                          # the growing tip
            lum[row[-1], col[-1]], ch[row[-1], col[-1]] = 1.0, ord("*")
    return Field(lum, np.broadcast_to(np.array(THREAD) / 255, (44, 90, 3)).copy(), ch, calm=True)


def ripples(t):                               # two rings leave the lily as it opens
    lum = np.zeros((44, 90))
    for t0 in (OPENS + 0.6, OPENS + 2.2):
        tr = t - t0
        if 0 < tr < 2.0:
            lum += 0.45 * (1 - tr / 2.0) * np.exp(-((RHO - tr * 190) / 12) ** 2)
    return Field(lum, np.broadcast_to(np.array(THREAD) / 255, (44, 90, 3)).copy(), calm=True)


def dust(t, s):                               # node glow, pollen burst, sparks
    img = np.zeros((704, 720, 3), np.float32)
    lum, ch, n = np.zeros((44, 90)), np.zeros((44, 90), int), 0
    for i, (x, y) in enumerate(NODES):
        v = lit(t, i) * (0.8 - 0.5 * smooth((t - 7) / 3))
        blit(img, 360 + x, 352 + y, 6 + 3 * beat(t), np.array(THREAD) / 255 * v)
    for k, (a, b, c, d) in enumerate(MOTE):
        if k < 24:                                         # the burst at full bloom
            p = (t - OPENS - 2.6) / 3.5
            r = (60 + 230 * d) * (1 - (1 - np.clip(p, 0, 1)) ** 2)
            x = 360 + np.cos(c * 6.283) * r
            y = 352 - 40 * p + np.sin(c * 6.283) * r * 0.8
            v = (1 - p) * (p > 0)
        else:                                              # pollen that keeps rising
            p = (t * (0.06 + 0.1 * s) + a) % 1
            x = 360 + (b - 0.5) * 330 * (0.3 + p) + 20 * np.sin(t * 0.9 + c * 6.3)
            y = 352 - p * 300
            v = np.sin(np.pi * p) * smooth((t - OPENS - 3) / 2)
        if v < 0.03:
            continue
        n += 1
        blit(img, x, y, 1.6 + 2.4 * d + 2 * s, np.array(GOLD) / 255 * v * 1.3)
        r_, q_ = int(y // 16), int(x // 8)
        if s > 0.2 and d > 0.5 and 0 <= r_ < 44 and 0 <= q_ < 90:
            lum[r_, q_], ch[r_, q_] = v, ord("*")
    f = Field(lum, np.ones((44, 90, 3)) * [1, 0.8, 0.5], ch, img, calm=True)
    f.n = n
    return f


def compose(t, wave=0.0, sparks=0.0):
    f = links(t).over(flowers(t), True).over(stamens(t), True)
    d = dust(t, sparks)
    f = f.over(ripples(t)).over(d)
    glow = np.exp(-((RHO - wave * 470) / 40) ** 2) * (1 - wave) * (wave > 0)
    f.lum = np.clip(f.lum + 0.4 * glow * (f.lum > 0.1), 0, 1)
    f.n = d.n
    return f


def connect(t, u):                            # threads reach out, nodes ignite
    f = compose(t)
    f.stats = dict(nodes=sum(lit(t, i) > 0.5 for i in range(7)),
                   links=sum(t > k[2] + 1.3 for k in LINKS), beat=beat(t))
    return f


def unfold(t, u):                             # the lily opens, tepal by tepal
    f = compose(t)
    q = [ease((t - OPENS) / 5.5 * 1.6 - 0.12 * j) for j in range(6)]
    f.stats = dict(petals=sum(p > 0.5 for p in q), open=sum(q) / 6, bpm=BPM)
    return f


def bloom(t, u):                              # it breathes, pollen rises
    f = compose(t)
    f.stats = dict(petals=6, pollen=f.n, bpm=BPM)
    return f


def finale(t, u):                             # glow wave and rising sparks
    f = compose(t, wave=smooth(u * 3), sparks=smooth(u * 2))
    f.stats = dict(petals=6, pollen=f.n, bpm=BPM)
    return f


SCENES = [(connect, 3.6), (unfold, 8.0), (bloom, 7.2), (finale, 5.0)]
if __name__ == "__main__":
    run(__file__, SCENES, NICK, PALETTE)
