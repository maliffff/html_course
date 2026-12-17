# Original music bed + SFX + voice mix for each video
import json, os, sys, numpy as np, subprocess
from scipy.io import wavfile
from scipy.signal import butter, lfilter
SR = 44100
W = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(3)
tt = lambda d: np.arange(int(SR * d)) / SR

def put(buf, x, at, g=1.0):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if 0 <= i < len(buf) and j > i: buf[i:j] += g * x[:j - i]

def env(n, a, r):
    e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] = np.minimum(e[-nr:], np.linspace(1, 0, nr)); return e

def sq(f, d, duty=.5):
    ph = (f * tt(d)) % 1; return np.where(ph < duty, 1.0, -1.0)

def tri(f, d):
    ph = (f * tt(d)) % 1; return 4 * np.abs(ph - .5) - 1

def bp(x, lo, hi):
    b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return lfilter(b, a, x)

def lp(x, f):
    b, a = butter(2, f / (SR / 2)); return lfilter(b, a, x)

N2F = lambda n: 440 * 2 ** ((n - 69) / 12)

STYLE = {  # root midi, bpm, progression (semitones), lead pattern
    'v1': (60, 116, [0, 9, 5, 7]),
    'v2': (62, 112, [0, 7, 9, 5]),
    'v3': (57, 120, [0, 5, 7, 3]),
}

def music(v, T):
    root, bpm, prog = STYLE[v]
    beat = 60 / bpm; bar = 4 * beat
    m = np.zeros(int(SR * T) + SR)
    nb = int(T / bar) + 2
    melody = [0, 4, 7, 12, 7, 4, 9, 7]
    for b in range(nb):
        at = b * bar; r = root + prog[b % 4]
        minor = (prog[b % 4] in (9, 3))
        third = 3 if minor else 4
        # bass (triangle) on 8ths with bounce
        for k in range(8):
            n = r - 24 + (12 if k % 4 == 3 else 0)
            x = tri(N2F(n), beat * .45) * env(int(SR * beat * .45), .005, .08)
            put(m, x, at + k * beat / 2, .32)
        # chord stabs (soft square, lowpassed) on offbeats
        for k in (1, 3, 5, 7):
            ch = sum(sq(N2F(r + iv), .16, .25) for iv in (0, third, 7)) / 3
            ch = lp(ch, 2400) * env(len(ch), .004, .1)
            put(m, ch, at + k * beat / 2, .07)
        # cute pluck lead (every other bar varies)
        for k in range(8):
            if (b % 2 == 1 and k in (3, 7)): continue
            iv = melody[(k + b * 3) % 8]
            iv = iv - 1 if (minor and iv == 4) else iv
            f = N2F(r + 12 + iv)
            x = (sq(f, .22, .125) * .6 + np.sin(2 * np.pi * 2 * f * tt(.22)) * .4) * np.exp(-tt(.22) * 14)
            put(m, lp(x, 5000), at + k * beat / 2, .055)
        # drums
        for k in range(4):
            tk = at + k * beat
            kk = tt(.25); fr = 50 + 110 * np.exp(-kk * 30)
            put(m, np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-kk * 12), tk, .55)
            if k in (1, 3):
                nz = rng.standard_normal(int(SR * .16))
                put(m, bp(nz, 1500, 7000) * np.exp(-tt(.16) * 22), tk, .22)
                put(m, np.sin(2 * np.pi * 190 * tt(.1)) * np.exp(-tt(.1) * 30), tk, .15)
        for k in range(8):
            nz = rng.standard_normal(int(SR * .04))
            put(m, bp(nz, 7000, 15000) * np.exp(-tt(.04) * 80), at + k * beat / 2 + beat / 4 * (k % 2 == 1) * 0, .08 if k % 2 else .05)
    m = m[:int(SR * T)]
    n = len(m); x = np.linspace(0, T, n)
    m *= np.minimum(1, x / .6) * np.minimum(1, (T - x) / 1.2)
    return m

def whoosh(d=.45):
    nz = rng.standard_normal(int(SR * d)); e = np.sin(np.pi * np.linspace(0, 1, len(nz))) ** 2
    out = np.zeros_like(nz); seg = 512
    for i in range(0, len(nz), seg):
        f = 400 + 5000 * (i / len(nz)); out[i:i + seg] = bp(nz[max(0, i - 2048):i + seg], f * .6, min(f * 1.6, 20000))[-len(nz[i:i + seg]):]
    return out * e

def popfx():
    d = .14; f = 300 + 900 * tt(d) / d; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt(d) * 25)

def ding(f=1568):
    d = .9; return (np.sin(2 * np.pi * f * tt(d)) + .5 * np.sin(2 * np.pi * f * 2.01 * tt(d)) + .25 * np.sin(2 * np.pi * f * 3 * tt(d))) * np.exp(-tt(d) * 5)

def boing():
    d = .4; f = 180 + 120 * np.sin(2 * np.pi * 9 * tt(d)) * np.exp(-tt(d) * 6) + 200 * tt(d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt(d) * 6)

def splash():
    d = .7; nz = rng.standard_normal(int(SR * d)); return bp(nz, 300, 4000) * np.exp(-tt(d) * 6) * (1 - np.exp(-tt(d) * 60))

def sizzle():
    d = 1.2; nz = rng.standard_normal(int(SR * d)); return bp(nz, 3000, 12000) * (0.5 + 0.5 * rng.random(len(nz)) ** 8) * np.sin(np.pi * np.linspace(0, 1, len(nz)))

def stampfx():
    d = .3; kk = tt(d); fr = 70 + 200 * np.exp(-kk * 40)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-kk * 14) + bp(rng.standard_normal(len(kk)), 200, 3000) * np.exp(-kk * 30) * .6

def sparkle():
    out = np.zeros(int(SR * 1.2))
    for i, n in enumerate([84, 88, 91, 96, 100]):
        put(out, np.sin(2 * np.pi * N2F(n) * tt(.5)) * np.exp(-tt(.5) * 9), i * .07, .5)
    return out

# per-video extra SFX: (scene, local time, fx, gain)
EXTRA = {
    'v1': [(0, .3, sparkle, .35), (1, .4, lambda: bp(rng.standard_normal(int(SR * 1.6)), 200, 2500) * .5, .25), (1, 2.4, ding, .3), (1, 3.8, lambda: ding(1318), .3), (2, 2.6, stampfx, .5), (3, .9, sparkle, .3), (4, 2.4, boing, .4)],
    'v2': [(0, .85, splash, .6), (0, 2.6, stampfx, .55), (1, 1.6, popfx, .3), (2, 1.0, ding, .25), (3, .2, popfx, .35), (3, 1.6, popfx, .35), (3, 3.2, popfx, .35), (3, 4.4, popfx, .35), (4, 1.8, boing, .4)],
    'v3': [(0, 0, sizzle, .25), (0, 2.0, stampfx, .55), (1, 3.4, stampfx, .55), (2, .8, sizzle, .25), (3, 2.6, popfx, .35), (4, .3, popfx, .35), (4, 1.6, popfx, .35), (4, 2.8, popfx, .35), (4, 4, boing, .4)],
}

for v in ('v1', 'v2', 'v3'):
    d = os.path.join(W, v); tl = json.load(open(os.path.join(d, 'timeline.json')))
    T = tl['total']; n = int(SR * T)
    sr, voice = wavfile.read(os.path.join(d, 'voice.wav')); voice = voice.astype(np.float32) / 32768
    voice = voice[:n] if len(voice) >= n else np.pad(voice, (0, n - len(voice)))
    mus = music(v, T)[:n]
    # duck music under voice
    e = np.abs(voice); win = int(SR * .12)
    sm = np.convolve(e, np.ones(win) / win, 'same'); act = np.clip(sm / (sm.max() * .15), 0, 1)
    act = np.convolve(act, np.ones(int(SR * .25)) / int(SR * .25), 'same')
    duck = 1 - .62 * act
    sfx = np.zeros(n)
    for i, s in enumerate(tl['scenes']):
        if i > 0: put(sfx, whoosh(), s['start'] - .2, .28)
        put(sfx, popfx(), s['start'] + .08, .3)
    for si, lt, fx, g in EXTRA[v]:
        put(sfx, fx(), tl['scenes'][si]['start'] + lt, g)
    mix = voice * 1.0 + mus * .55 * duck + sfx * .8
    mix = mix / max(1e-6, np.abs(mix).max()) * .95
    wavfile.write(os.path.join(d, 'mix.wav'), SR, (mix * 32767).astype(np.int16))
    print(v, 'mixed')
