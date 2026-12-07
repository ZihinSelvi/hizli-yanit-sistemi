# Mutlu, huzurlu, güven veren ama enerjik altyapı: 100 BPM, Re majör, sıcak tınılar.
# Sert kick, gürültü yükselişi, crash ve trampet rulosu yok.
import numpy as np, wave

SR = 44100; DUR = 41.2; N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(3)
BEAT = 0.6; DROP = 2.75; OFF = DROP % (BEAT * 4)   # akor ölçüleri 2.75'ten başlayacak şekilde hizalı
BAR = BEAT * 4; STOP = DUR - 1.1

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def add(sig, t, g=1.0, pan=0.0):
    i = int(t * SR)
    if i < 0: sig = sig[-i:]; i = 0
    if i >= N: return
    sig = sig[: N - i] * g
    L[i:i + len(sig)] += sig * (1 - max(pan, 0)) ; R[i:i + len(sig)] += sig * (1 + min(pan, 0))
def tt(n): return np.arange(n) / SR
def lp(x, k): return np.convolve(x, np.ones(k) / k, mode='same') if k > 1 else x

# Akorlar: D(add9)  A/C#  Bm7  Gmaj7
CH = [[62, 66, 69, 76], [61, 64, 69, 73], [59, 62, 66, 69], [59, 62, 66, 67]]
ROOT = [38, 37, 35, 43]
def ci(t): return int(np.floor((t - OFF) / BAR)) % 4

def warm(f, n, harm=4, det=0.0):
    x = np.zeros(n); t = tt(n)
    for h in range(1, harm + 1): x += np.sin(2 * np.pi * f * (1 + det) * h * t) / (h ** 1.6)
    return x

# ---- Yumuşak pad (baştan sona)
b = -1
while True:
    t0 = OFF + b * BAR
    if t0 > STOP: break
    n = int((BAR + 0.5) * SR); k = b % 4; sig = np.zeros(n)
    for m in CH[k][:3]: sig += warm(hz(m), n, 3, .002) + warm(hz(m), n, 3, -.002)
    t = tt(n); e = np.minimum(t / 0.5, 1) * np.clip((n / SR - t) / 0.5, 0, 1)
    add(sig * e, t0, 0.05 if t0 < DROP else 0.06)
    b += 1

# ---- Kalimba/marimba melodik desen (neşeli, senkoplu)
def kalimba(m, d=0.45):
    n = int(0.9 * SR); t = tt(n); f = hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t / d) + 0.25 * np.sin(2 * np.pi * f * 4.0 * t) * np.exp(-t / 0.05)
            + 0.15 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / (d * 0.6))) * np.minimum(t / 0.002, 1)
PAT = [(0, 0), (0.75, 1), (1.5, 2), (2.0, 3), (2.75, 2), (3.25, 1)]   # (vuruş, akor notası)
b = -1
while True:
    t0 = OFF + b * BAR
    if t0 > STOP - 0.3: break
    k = b % 4
    for beat, idx in PAT:
        t = t0 + beat * BEAT
        if t < 0 or t > STOP: continue
        g = 0.13 if t < DROP else 0.15
        add(kalimba(CH[k][idx] + 12), t, g, pan=-0.3 if idx % 2 else 0.3)
    b += 1

# ---- Glockenspiel melodisi (fiyat ve kapanış bölümünde, umut veren)
MEL = [(0, 78), (1, 76), (1.5, 74), (2, 76), (3, 81)]
def glock(m):
    n = int(1.2 * SR); t = tt(n); f = hz(m)
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.12)) * np.exp(-t / 0.5)
b = 0
while True:
    t0 = DROP + b * BAR
    if t0 > STOP - 0.5: break
    if t0 >= 28.1:
        for beat, m in MEL: add(glock(m), t0 + beat * BEAT, 0.07, 0.15)
    b += 1

# ---- Bas (sıcak, yuvarlak)
def bass(m, d):
    n = int(d * SR); t = tt(n); f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return x * np.minimum(t / 0.01, 1) * np.minimum(1, (d - t) / 0.06)
t0 = DROP
while t0 < STOP - 0.01:
    k = ci(t0 + 0.01)
    add(bass(ROOT[k], BEAT * 1.4), t0, 0.26)
    add(bass(ROOT[k], BEAT * 0.9), t0 + BEAT * 1.5, 0.20)
    add(bass(ROOT[k] + 7, BEAT * 0.9), t0 + BEAT * 2.5, 0.18)
    t0 += BAR

# ---- Hafif davul: yumuşak kick (1 ve 3), el çırpma (2 ve 4), shaker (8'lik)
def kick():
    n = int(0.3 * SR); t = tt(n); f = 48 + 60 * np.exp(-t / 0.03)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
def clap():
    n = int(0.25 * SR); x = rng.standard_normal(n); x = lp(x, 4) - lp(x, 25)
    t = tt(n); return x * np.exp(-t / 0.07) * np.minimum(t / 0.004, 1)
def shaker(g=1.0):
    n = int(0.09 * SR); x = rng.standard_normal(n); x = x - lp(x, 4)
    t = tt(n); return x * np.minimum(t / 0.012, 1) * np.exp(-t / 0.025) * g
t = DROP; k = 0
while t < STOP - 0.01:
    if k % 2 == 0: add(kick(), t, 0.42)
    else: add(clap(), t, 0.15, 0.05)
    add(shaker(1.0), t + BEAT / 2, 0.055, -0.3); add(shaker(0.6), t, 0.035, -0.3)
    t += BEAT; k += 1

# ---- Geçişlerde yumuşak "parıltı" (chime), açılışta yükselen arpej
def chime(ms, t, g=0.06):
    for j, m in enumerate(ms): add(glock(m), t + j * 0.06, g, 0.2 if j % 2 else -0.2)
chime([74, 78, 81, 86], DROP - 0.3, 0.07)
for tc in (7.6, 10.95, 14.2, 18.1, 21.6, 25.2, 28.85, 33.2, 36.95): chime([78, 81, 86], tc, 0.045)
chime([81, 86, 90], 12.45, 0.06)   # anahtar teslim
for j, m in enumerate([62, 66, 69, 74, 78, 81]): add(kalimba(m + 12, 0.3), 1.2 + j * 0.24, 0.08, 0.0)

# ---- Final: sıcak açık akor + chime
n = int(1.6 * SR); t = tt(n); sig = np.zeros(n)
for m in [50, 57, 62, 66, 69, 76]: sig += warm(hz(m), n, 3)
add(sig * np.minimum(t / 0.03, 1) * np.exp(-t / 0.7), STOP, 0.05)
chime([74, 78, 81, 86, 90], STOP, 0.07)

# ---- Yankı (sıcaklık), giriş/çıkış yumuşatma, normalizasyon
def verb(x, ds, fb=0.45):
    y = x.copy()
    for d in ds:
        k = int(d * SR); z = np.zeros_like(x)
        for r in range(1, 7): z[k * r:] += x[:-k * r] * fb ** r
        y += lp(z, 6) * 0.22
    return y
L = verb(L, (0.043, 0.067, 0.089, 0.113)); R = verb(R, (0.049, 0.071, 0.097, 0.121))
fade = np.ones(N); fade[:int(.3 * SR)] = np.linspace(0, 1, int(.3 * SR)); fade[-int(.6 * SR):] = np.linspace(1, 0, int(.6 * SR))
mix = np.stack([L * fade, R * fade], 1)
mix /= np.sqrt(np.mean(mix ** 2)) / 0.13
mix *= min(1.0, 0.89 / np.abs(mix).max())
pcm = (np.clip(mix, -1, 1) * 32767).astype('<i2')
with wave.open('music.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok peak', float(np.abs(mix).max()), 'rms', float(np.sqrt(np.mean(mix ** 2))))
