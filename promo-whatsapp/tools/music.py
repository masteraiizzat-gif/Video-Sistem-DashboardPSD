"""Muzik & SFX disintesis sendiri (tiada lesen pihak ketiga). 120 BPM, 30 s."""
import sys, numpy as np, scipy.io.wavfile as w
from scipy.signal import butter, lfilter
SR = 48000; DUR = 30.0; BEAT = 0.5
rng = np.random.default_rng(7)
N = int(SR * DUR); L = np.zeros(N); R = np.zeros(N)
def t_(d): return np.arange(int(SR * d)) / SR
def lp(x, f): b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)
def hp(x, f): b, a = butter(2, f / (SR / 2), 'high'); return lfilter(b, a, x)
def bp(x, f1, f2): b, a = butter(2, [f1 / (SR / 2), f2 / (SR / 2)], 'band'); return lfilter(b, a, x)
def add(sig, at, g=1.0, pan=0.0):
    i = int(at * SR); j = min(N, i + len(sig)); s = sig[:j - i] * g
    L[i:j] += s * (1 - max(0, pan)); R[i:j] += s * (1 + min(0, pan))
def kick():
    t = t_(0.35); f = 45 + 95 * np.exp(-t * 30); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 9)
def clap():
    t = t_(0.22); n = bp(rng.standard_normal(len(t)), 900, 3500)
    env = np.exp(-t * 22) + 0.6 * np.exp(-((t - 0.012) * 300) ** 2)
    return n * env * 0.8
def hat():
    t = t_(0.06); return hp(rng.standard_normal(len(t)), 7000) * np.exp(-t * 70) * 0.35
def tick(hi):
    t = t_(0.05); f = 2400 if hi else 1800
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 120) * 0.35
def note(f, d, kind='saw', cut=1800):
    t = t_(d)
    if kind == 'saw': x = 2 * ((t * f) % 1) - 1
    elif kind == 'tri': x = 2 * np.abs(2 * ((t * f) % 1) - 1) - 1
    else: x = np.sin(2 * np.pi * f * t)
    return lp(x, cut)
def env(x, a=0.005, r=0.1):
    n = len(x); e = np.ones(n); ia = int(a * SR); ir = int(r * SR)
    e[:ia] = np.linspace(0, 1, ia); e[-ir:] *= np.linspace(1, 0, ir); return x * e
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
# chords per 2 s bar: Am F C G  (midi roots for bass, triads for pluck/pad)
CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]
# 0-6 s: tension (clock tick + drone + riser)
for k in range(12): add(tick(k % 2 == 0), k * BEAT, 1.0, 0.3 if k % 2 else -0.3)
dr = t_(6.0); drone = (np.sin(2 * np.pi * 55 * dr) + 0.5 * np.sin(2 * np.pi * 55.4 * dr)) * 0.18
add(drone * np.linspace(0.3, 1, len(dr)), 0)
rz = t_(1.6); riser = hp(rng.standard_normal(len(rz)), 1500) * np.linspace(0, 1, len(rz)) ** 2 * 0.35
add(riser, 4.4)
# 6 s impact
imp = kick() * 1.4; add(imp, 6.0); cz = t_(1.5); add(hp(rng.standard_normal(len(cz)), 4000) * np.exp(-cz * 3) * 0.3, 6.0)
# 6-23 s groove, 23-25.5 breakdown, 25.5 impact + pad tail
for b in range(int(6 / BEAT), int(30 / BEAT)):
    t0 = b * BEAT; bar = int((t0 - 6) // 2) % 4; root, tri = CH[bar]
    groove = 6 <= t0 < 23; brk = 23 <= t0 < 25.5
    if groove:
        add(kick(), t0, 0.9)
        if b % 2 == 1: add(clap(), t0, 0.55)
        add(hat(), t0 + BEAT / 2, 1.0, 0.2)
        add(env(note(mid(root), BEAT * 0.9, 'saw', 380), 0.004, 0.08) * 0.32, t0)
    if groove or brk:
        st = sum(env(note(mid(m + 12), 0.22, 'tri', 3000), 0.002, 0.15) for m in tri) * 0.07
        add(st, t0 + BEAT / 2, 1.0, -0.25 if b % 2 else 0.25)
add(hp(rng.standard_normal(int(SR * 1.0)), 1200) * np.linspace(0, 1, SR) ** 2 * 0.3, 24.5)
add(kick() * 1.3, 25.5)
pt = 4.5; pad = sum(env(note(mid(m), pt, 'saw', 1200), 0.3, 2.5) for m in [48, 55, 60, 64, 67, 74]) * 0.06
add(pad, 25.5); add(pad * 0.6, 25.52, 1.0, 0.4)
# pad under groove (soft)
for bar in range(8):
    t0 = 6 + bar * 2
    if t0 >= 25.5: break
    _, tri = CH[bar % 4]
    p = sum(env(note(mid(m), 2.0, 'saw', 900), 0.2, 0.4) for m in tri) * 0.035
    add(p, t0)
mix = np.stack([L, R], 1); fade = int(SR * 1.2); mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
mix = mix / np.abs(mix).max() * 0.85
out = sys.argv[1]
w.write(f"{out}/music.wav", SR, (mix * 32767).astype(np.int16))
# SFX
t = t_(0.45); wh = bp(rng.standard_normal(len(t)), 400, 5000) * np.sin(np.pi * t / t[-1]) ** 2 * 0.6
w.write(f"{out}/whoosh.wav", SR, (wh * 32767).astype(np.int16))
t = t_(0.12); pop = np.sin(2 * np.pi * (300 + 900 * np.exp(-t * 40)) * t) * np.exp(-t * 35) * 0.7
w.write(f"{out}/pop.wav", SR, (pop * 32767).astype(np.int16))
t = t_(0.9); ding = (np.sin(2 * np.pi * 1318.5 * t) + 0.5 * np.sin(2 * np.pi * 2637 * t)) * np.exp(-t * 5) * 0.45
w.write(f"{out}/ding.wav", SR, (ding * 32767).astype(np.int16))
t = t_(0.09); cl = (0.5 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 70) + 0.25 * np.sin(2 * np.pi * 900 * t) * np.exp(-t * 50)) * 0.6
w.write(f"{out}/click.wav", SR, (cl * 32767).astype(np.int16))
print("ok")
