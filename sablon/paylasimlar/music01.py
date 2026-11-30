"""Reels 1 için özgün müzik: 120 BPM, A minör (Am-F-C-G), 28.5 sn, 48 kHz stereo WAV."""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
DUR = 28.5
BPM = 120
BEAT = 60 / BPM
N = int(SR * DUR)
rng = np.random.default_rng(7)
CUTS = [3.5, 7.5, 12.5, 17.0, 21.5, 24.5]  # sahne geçişleri
ACCENT = 13.5                             # cıvatanın üstü çiziliyor


def lp(x, f, o=2):
    return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)


def hp(x, f, o=2):
    return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)


def bp(x, f1, f2, o=2):
    return sosfilt(butter(o, [f1, f2], "band", fs=SR, output="sos"), x)


def place(buf, sig, t, gain=1.0):
    i = int(t * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i] * gain


def tt(d):
    return np.arange(int(d * SR)) / SR


def kick():
    t = tt(0.4)
    f = 45 + 85 * np.exp(-t * 32)
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 8.5)
    s[:240] += hp(rng.normal(0, 0.9, 240), 2500) * np.linspace(1, 0, 240)
    return np.tanh(s * 1.6)


def clap():
    t = tt(0.3)
    n = bp(rng.normal(0, 1, len(t)), 900, 5000) * np.exp(-t * 16)
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.4
    return (n + body) * 0.8


def hat(open_=False):
    t = tt(0.25 if open_ else 0.06)
    n = hp(rng.normal(0, 1, len(t)), 7000, 4) * np.exp(-t * (14 if open_ else 70))
    return n * 0.35


def saw(freq, t, harm=24):
    s = np.zeros_like(t)
    for k in range(1, harm + 1):
        if freq * k > SR / 2.2:
            break
        s += np.sin(2 * np.pi * freq * k * t) / k
    return s


def square(freq, t, harm=11):
    s = np.zeros_like(t)
    for k in range(1, harm + 1, 2):
        if freq * k > SR / 2.2:
            break
        s += np.sin(2 * np.pi * freq * k * t) / k
    return s


def note(m):
    return 440.0 * 2 ** ((m - 69) / 12)


# Akorlar (MIDI kök, üçlü): Am, F, C, G — her akor bir ölçü (2 sn)
CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]

drums = np.zeros(N)
bass = np.zeros(N)
pad = np.zeros(N)
arp = np.zeros(N)
fx = np.zeros(N)

nbeats = int(DUR / BEAT)
for b in range(nbeats):
    t0 = b * BEAT
    if t0 >= 27.5:
        break
    place(drums, kick(), t0, 0.75)
    if b % 2 == 1:
        place(drums, clap(), t0, 1.1)
    place(drums, hat(), t0 + BEAT / 2, 1.8)
    place(drums, hat(), t0, 0.7)
    if t0 >= 7.5:  # 16'lık hihat ile enerji artışı
        place(drums, hat(), t0 + BEAT / 4, 0.55)
        place(drums, hat(), t0 + 3 * BEAT / 4, 0.55)

# Sidechain zarfı (bas ve ped kick ile nefes alır)
sc = np.ones(N)
for b in range(nbeats):
    i = int(b * BEAT * SR)
    L = int(0.25 * SR)
    seg = 1 - 0.65 * np.exp(-np.arange(L) / SR * 14)
    sc[i:i + L] = np.minimum(sc[i:i + L], seg[: len(sc[i:i + L])])

bar = 2 * BEAT * 2  # 4 vuruş = 2 sn
for k in range(int(DUR / bar) + 1):
    root, tri = CH[k % 4]
    tb = k * bar
    if tb >= 27.5:
        break
    # Bas: sekizlikler
    for e in range(8):
        te = tb + e * BEAT / 2
        if te >= 27.5:
            break
        t = tt(BEAT / 2 * 0.95)
        env = np.minimum(1, t / 0.004) * (0.55 + 0.45 * np.exp(-t * 10))
        s = (lp(saw(note(root), t), 1100) + 0.5 * lp(saw(note(root + 12), t), 1600)) * env
        place(bass, s, te, 0.33)
    # Ped
    t = tt(bar)
    env = np.minimum(1, t / 0.25) * np.minimum(1, (bar - t) / 0.2)
    s = sum(saw(note(m + 12), t, 12) + saw(note(m + 12) * 1.004, t, 12) for m in tri)
    place(pad, lp(s, 2600) * env, tb, 0.09)
    # Arp: 3.5 sn'den sonra on altılıklar
    if tb + bar > 3.5:
        seq = [tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[1] + 24]
        for e in range(16):
            te = tb + e * BEAT / 4
            if te < 3.5 or te >= 27.5:
                continue
            m = seq[e % 4]
            t = tt(BEAT / 4)
            s = lp(square(note(m), t), 5000) * np.exp(-t * 14)
            place(arp, s, te, 0.42)

# Geçiş sesleri: yükselen hışırtı + darbe
for c in CUTS:
    d = 0.45
    t = tt(d)
    noise = rng.normal(0, 1, len(t))
    sw = np.zeros_like(noise)
    y = 0.0
    for i in range(len(noise)):
        a = 0.02 + 0.5 * (i / len(noise)) ** 2
        y += a * (noise[i] - y)
        sw[i] = y
    sw = hp(sw, 300) * (t / d) ** 2
    place(fx, sw, c - d, 0.5)
    tb_ = tt(0.6)
    boom = np.sin(2 * np.pi * 52 * tb_) * np.exp(-tb_ * 6)
    place(fx, boom, c, 0.55)

# Cıvata vurgusu: metalik tık + alçak darbe
t = tt(0.35)
clank = (np.sin(2 * np.pi * 1850 * t) + 0.6 * np.sin(2 * np.pi * 2730 * t) + 0.4 * np.sin(2 * np.pi * 4110 * t)) * np.exp(-t * 22)
place(fx, clank * 0.35 + np.sin(2 * np.pi * 70 * t) * np.exp(-t * 9) * 0.5, ACCENT, 0.8)

# Final: son vuruşta akor + kuyruk
t = tt(1.0)
fin = sum(saw(note(m + 12), t, 14) for m in [57, 60, 64]) * np.exp(-t * 3.2)
place(pad, lp(fin, 2000), 27.5, 0.12)
place(drums, kick(), 27.5, 1.0)
place(drums, hat(True), 27.5, 0.5)

# Basit oda yankısı (gönderim)
ir_t = tt(0.9)
ir = rng.normal(0, 1, len(ir_t)) * np.exp(-ir_t * 6.5)
ir = lp(ir, 5000)
ir /= np.sqrt(np.sum(ir ** 2))
send = clap_send = 0.0
wet_src = arp * 0.8 + pad * 0.5 + fx * 0.3

mix_dry = drums * 1.0 + bass * sc + pad * sc + arp * 1.0 + fx * 1.0
wet = fftconvolve(wet_src, ir)[:N] * 0.35

L = mix_dry + wet
# Hafif stereo: arp ve ped için küçük gecikme farkı
delay = int(0.012 * SR)
Rch = mix_dry + np.concatenate([np.zeros(delay), wet[:-delay]])
st = np.stack([L, Rch], axis=1)
st = hp(st.T, 28).T
# Bitiş sönümü
fade = np.ones(N)
fl = int(0.6 * SR)
fade[-fl:] = np.linspace(1, 0, fl) ** 1.5
st *= fade[:, None]
# Yumuşak sınırlama ve seviye
st = st / (np.max(np.abs(st)) + 1e-9) * 1.4
st = np.tanh(st)
rms = np.sqrt(np.mean(st ** 2))
st *= 10 ** (-15 / 20) / rms        # ~ -15 dBFS RMS
peak = np.max(np.abs(st))
if peak > 0.93:
    st *= 0.93 / peak
wavfile.write("/home/claude/work/out/reel01/muzik.wav", SR, (st * 32767).astype(np.int16))
print("ok rms dBFS", round(20 * np.log10(np.sqrt(np.mean(st ** 2))), 1), "peak", round(float(np.max(np.abs(st))), 3))
