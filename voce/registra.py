"""Registra la voce delle animazioni.  python3 voce/registra.py CARTELLA_MODELLO [scena | scena:passo ...]
Modello: Supertonic 3 (Supertone, licenza OpenRAIL-M), formato sherpa-onnx. Servono sherpa-onnx, numpy, soundfile e ffmpeg.
Scrive docs/audio/<scena>-<passo>.mp3 e, per scena, voce/tempi/<scena>.json; unisci.py crea docs/audio/tempi.js.
Se è installato torchaudio, ogni frase viene riascoltata con un riconoscitore italiano e rifatta se non si capisce."""
import sys, json, re, subprocess, pathlib, tempfile, difflib, unicodedata
import numpy as np, sherpa_onnx as so, soundfile as sf
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI)); sys.dont_write_bytecode = True
from testi import TESTI
VOCE, PASSI, VEL = 0, 20, 1.0
M = pathlib.Path(sys.argv[1]); A = QUI.parent/'docs/audio'; (QUI/'tempi').mkdir(exist_ok=True)
tts = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(num_threads=1, supertonic=so.OfflineTtsSupertonicModelConfig(*[str(M/f) for f in ('duration_predictor.onnx', 'text_encoder.onnx', 'vector_estimator.onnx', 'vocoder.onnx', 'tts.json', 'unicode_indexer.bin', 'voice.bin')]))))
try:
    import torch, torchaudio; torch.set_num_threads(1); B = torchaudio.pipelines.VOXPOPULI_ASR_BASE_10K_IT; asr, lab = B.get_model(), B.get_labels()
except ImportError: asr = None
def piatto(z): return re.sub('[^a-z]', '', unicodedata.normalize('NFD', z.lower())).replace('okay', 'ochei').replace('excel', 'exel')
def capito(x, sr, t):
    if not asr: return 1, ''
    w = torchaudio.functional.resample(torch.tensor(x)[None], sr, B.sample_rate)
    with torch.inference_mode(): e = asr(w)[0][0].argmax(-1).unique_consecutive().tolist()
    h = ''.join(lab[i] for i in e if i).replace('|', ' ').lower(); return difflib.SequenceMatcher(None, piatto(t), piatto(h), autojunk=False).ratio(), h
def frase(t):
    m = (-1, None, '')
    for _ in range(5):
        g = so.GenerationConfig(); g.sid = VOCE; g.num_steps = PASSI; g.speed = VEL; g.extra = {'lang': 'it'}
        a = tts.generate(t.replace('’', "'"), g); x = np.array(a.samples, 'float32'); q = np.where(abs(x) > .012)[0]; x = x[max(0, q[0]-1200):q[-1]+3500]
        r, h = capito(x, a.sample_rate, t)
        if r > m[0]: m = (r, x, h)
        if r >= .95: break
    print(f'{m[0]:.2f} {len(m[1])/a.sample_rate:4.1f}s {t}' + (f'\n       -> {m[2]}' if m[0] < .95 else ''), flush=True); return m[1], a.sample_rate
for s in sys.argv[2:] or TESTI:
    s, _, solo = s.partition(':'); J = QUI/'tempi'/f'{s}.json'; out = json.loads(J.read_text()) if solo else [None]*len(TESTI[s])
    for i, fr in enumerate(TESTI[s], 1):
        if solo and i != int(solo): continue
        pz, ini, n = [], [], 0
        for k, t in enumerate(fr):
            x, sr = frase(t)
            if k: z = np.zeros(int(.42*sr), 'float32'); pz.append(z); n += len(z)
            ini.append(round(n/sr, 2)); pz.append(x); n += len(x)
        with tempfile.NamedTemporaryFile(suffix='.wav') as w:
            sf.write(w.name, np.concatenate(pz), sr)
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w.name, '-af', 'highpass=f=70,loudnorm=I=-17:TP=-2:LRA=7', '-ar', '44100', '-ac', '1', '-b:a', '64k', str(A/f'{s}-{i}.mp3')], check=True)
        out[i-1] = {'d': round(n/sr, 2), 'f': ini}
    J.write_text(json.dumps(out))
