"""Compone il sottofondo: piano morbido, tappeto caldo e qualche nota di kalimba. Musica originale, nessun campione esterno."""
import numpy as np, soundfile as sf, subprocess, pathlib, tempfile
SR = 44100; T = 60/66; BATT = 20; r = np.random.default_rng(4); N = int((BATT*4*T + 1)*SR); L, R = np.zeros(N), np.zeros(N)
hz = lambda m: 440*2**((m-69)/12)
def metti(t, x, pan=0., v=1.):
    i = int(t*SR); x = x[:max(0, N-i)]*v; L[i:i+len(x)] += x*np.cos((pan+1)*np.pi/4); R[i:i+len(x)] += x*np.sin((pan+1)*np.pi/4)
def piano(m, d=3.2):
    t = np.arange(int(d*SR))/SR; f = hz(m); return sum(a*np.sin(2*np.pi*f*k*(1+.0003*k*k)*t)*np.exp(-t*(1.1+k*.9)) for k, a in ((1, 1), (2, .32), (3, .1), (4, .04)))*np.minimum(1, t/.012)*np.minimum(1, (d-t)/.3)
def kalimba(m, d=2.2):
    t = np.arange(int(d*SR))/SR; f = hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6) + .18*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16))*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.3)
def tappeto(m, d):
    t = np.arange(int(d*SR))/SR; f = hz(m); e = np.minimum(1, t/1.4)*np.minimum(1, (d-t)/1.6); return sum(np.sin(2*np.pi*f*q*t + p) for q, p in ((.9985, 0), (1.0015, 1), (2.001, 2)))/3*e*(1+.12*np.sin(2*np.pi*.2*t))
ACC = [(41, 57, 60, 64, 67), (45, 55, 60, 64, 67), (38, 57, 60, 65, 69), (43, 57, 59, 62, 65), (36, 55, 59, 64, 67)]  # Fa9, La-7, Re-7, Sol7, Do7+
GIRO = [0, 1, 2, 3, 0, 4, 2, 3, 0, 1, 2, 3, 2, 3, 4, 4, 0, 3, 4, 4]; SCALA = [72, 74, 76, 79, 81, 84]; q = 2
for b, a in enumerate(GIRO):
    c, t0 = ACC[a], b*4*T; ult = b == BATT-1
    for m in c[1:4]: metti(t0, tappeto(m, 4*T+1.2), (m-60)/14, .085)
    metti(t0, piano(c[0], 4), 0, .42)
    if ult: continue
    for k, (n, v) in enumerate(((1, .2), (3, .16), (2, .17), (4, .15), (3, .15), (2, .13))): metti(t0 + (k*.5+.5)*T*1.14 + r.normal(0, .008), piano(c[n]), (n-2.5)*.22, v*r.uniform(.85, 1.1))
    if b >= 2 and b % 4 != 3:
        for x in sorted(r.choice([0, 1, 1.5, 2, 3, 3.5], 2 + b % 2, replace=False)): q = int(np.clip(q + r.integers(-2, 3), 0, 5)); metti(t0 + x*T, kalimba(SCALA[q]), r.uniform(-.5, .5), .11)
n = int(2.4*SR); im = [r.normal(0, 1, n)*np.exp(-np.arange(n)/SR*2.6)*np.minimum(1, np.arange(n)/SR/.02) for _ in 'LR']
def sala(x, h): m = len(x)+n; y = np.fft.irfft(np.fft.rfft(x, m)*np.fft.rfft(h, m), m)[:len(x)]; return x + y/np.sqrt((h**2).sum())*.38
y = np.stack([sala(L, im[0]), sala(R, im[1])], 1); f = np.fft.rfft(y, axis=0); w = np.fft.rfftfreq(len(y), 1/SR); y = np.fft.irfft(f/np.sqrt(1+(w[:, None]/2600)**4), len(y), axis=0)
k = int(2.5*SR); y[-k:] *= (np.linspace(1, 0, k)**1.5)[:, None]; y *= .8/abs(y).max()
with tempfile.NamedTemporaryFile(suffix='.wav') as wv:
    sf.write(wv.name, y, SR); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wv.name, '-af', 'loudnorm=I=-36:TP=-9:LRA=11', '-ar', '44100', '-b:a', '80k', str(pathlib.Path(__file__).resolve().parent.parent/'docs/audio/sottofondo.mp3')], check=True)
print(len(y)/SR)
