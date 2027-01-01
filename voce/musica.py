"""Compone il sottofondo: ukulele pizzicato, contrabbasso, glockenspiel e uno schiocco leggero. Allegro ma discreto. Musica originale, nessun campione esterno."""
import numpy as np, soundfile as sf, subprocess, pathlib, tempfile
SR = 44100; BPM = 104; T = 60/BPM; BATT = 32; r = np.random.default_rng(11); N = int((BATT*4*T + .6)*SR); L, R = np.zeros(N), np.zeros(N)
hz = lambda m: 440*2**((m-69)/12)
def metti(t, x, pan=0., v=1.):
    i = int(max(0, t)*SR); x = x[:max(0, N-i)]*v; L[i:i+len(x)] += x*np.cos((pan+1)*np.pi/4); R[i:i+len(x)] += x*np.sin((pan+1)*np.pi/4)
def corda(m, d=.9, chiaro=.5):  # corda pizzicata (Karplus-Strong)
    from scipy.signal import lfilter
    f = hz(m); p = int(SR/f - .5); b = r.uniform(-1, 1, p); b = lfilter([chiaro], [1, chiaro-1], b); b -= b.mean(); x = np.zeros(int(d*SR)); x[:p] = b
    y = lfilter([1], np.r_[1, np.zeros(p-1), -.4975, -.4975], x)
    y = np.interp(np.arange(len(y))*(p+.5)*f/SR, np.arange(len(y)), y, right=0)  # accordatura precisa
    return y/abs(y).max()*np.minimum(1, (d-np.arange(len(y))/SR)/.12)
def basso(m, d=.5): t = np.arange(int(d*SR))/SR; f = hz(m); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*4)*np.minimum(1, t/.006)*np.minimum(1, (d-t)/.05)
def campana(m, d=1.1): t = np.arange(int(d*SR))/SR; f = hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.3*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*11))*np.minimum(1, t/.002)*np.minimum(1, (d-t)/.1)
def schiocco(d=.09): n = int(d*SR); t = np.arange(n)/SR; x = r.normal(0, 1, n); return np.diff(x, prepend=0)*np.exp(-t*70)*.5
UKE = {'C': (67, 60, 64, 72), 'G': (67, 62, 67, 71), 'Am': (69, 60, 64, 69), 'F': (69, 60, 65, 69), 'D7': (69, 62, 66, 72)}; FOND = {'C': 36, 'G': 43, 'Am': 45, 'F': 41, 'D7': 38}
A = 'C C F G C C F G'.split(); B = 'F G C C F G C G'.split(); C2 = 'C G F G C G F C'.split(); GIRO = A + B + A + C2
MEL = {0: [(0, 76), (1, 79), (1.5, 79), (2.5, 81), (3, 79)], 2: [(0, 77), (1, 76), (1.5, 74), (2.5, 72)], 3: [(0, 74), (1.5, 76), (2, 74)], 4: [(0, 76), (1, 79), (1.5, 79), (2.5, 84)], 6: [(0, 81), (1, 79), (1.5, 77), (2.5, 74)], 7: [(0, 71), (1, 74), (2, 79)]}
MELB = {0: [(0, 81), (.5, 84), (1.5, 81)], 1: [(0, 83), (.5, 86), (1.5, 83)], 2: [(0, 84), (1.5, 79), (2, 76)], 4: [(0, 81), (.5, 84), (1.5, 81)], 5: [(0, 79), (.5, 83), (1.5, 86)], 6: [(0, 84), (2, 79), (3, 84)]}
sw = lambda b: b + (.09 if b % 1 else 0)  # un filo di swing
for b, a in enumerate(GIRO):
    t0 = b*4*T; ult = b == BATT-1; f = FOND[a]
    for k, m in ((0, f), (2, f+7 if f < 41 else f-5)): metti(t0+k*T, basso(m), 0, .34)
    if ult: [metti(t0+i*.02, corda(m, 2.2), -.2, .16) for i, m in enumerate(UKE[a])]; metti(t0, campana(84, 2), .3, .1); continue
    for k, v, giu in ((1, .15, 1), (1.5, .08, 0), (2.5, .09, 0), (3, .15, 1), (3.5, .08, 0)):
        for i, m in enumerate(UKE[a] if giu else UKE[a][::-1]): metti(t0+sw(k)*T+i*.011+r.normal(0, .003), corda(m, .55), -.25, v*r.uniform(.85, 1.1))
    if b >= 8:
        for k in (1, 3): metti(t0+k*T, schiocco(), .35, .05)
    if b >= 4:
        for k, m in (MELB if 8 <= b < 16 or b >= 24 and b % 2 else MEL).get(b % 8, []): metti(t0+sw(k)*T, campana(m), .25, .085)
y = np.stack([L, R], 1); n = int(.9*SR); h = r.normal(0, 1, (n, 2))*np.exp(-np.arange(n)/SR*6)[:, None]; h /= np.sqrt((h**2).sum(0)); m = len(y)+n
y = y + np.fft.irfft(np.fft.rfft(y, m, axis=0)*np.fft.rfft(h, m, axis=0), m, axis=0)[:len(y)]*.16
F = np.fft.rfft(y, axis=0); w = np.fft.rfftfreq(len(y), 1/SR)[:, None]; y = np.fft.irfft(F/np.sqrt(1+(w/5200)**4)*np.minimum(1, w/60), len(y), axis=0); y *= .8/abs(y).max()
with tempfile.NamedTemporaryFile(suffix='.wav') as wv:
    sf.write(wv.name, y, SR); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wv.name, '-af', 'volume=-24dB', '-ar', '44100', '-b:a', '80k', str(pathlib.Path(__file__).resolve().parent.parent/'docs/audio/sottofondo.mp3')], check=True)
print(len(y)/SR)
