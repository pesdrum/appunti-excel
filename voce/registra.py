"""Registra la voce delle animazioni con Qwen3-TTS (Alibaba Qwen, licenza Apache 2.0, da Hugging Face).
  python3 voce/registra.py prepara f MODELLO_VOICEDESIGN      crea qualche voce di riferimento in voce/riferimento/
  python3 voce/registra.py incidi f MODELLO_BASE [scena | scena:passo ...]
f = femminile, m = maschile. Servono qwen-tts, torchaudio, soundfile e ffmpeg.
Ogni passo è detto tutto di seguito, così l'intonazione è continua. Un riconoscitore italiano lo riascolta:
controlla che si capisca e trova l'istante in cui comincia ogni frase. Poi: python3 voce/unisci.py"""
import sys, json, re, subprocess, pathlib, tempfile, difflib, unicodedata, time
import numpy as np, soundfile as sf, torch, torchaudio
from qwen_tts import Qwen3TTSModel
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI)); sys.dont_write_bytecode = True
from testi import TESTI
STILE = {
 'f': 'Una donna italiana di 40 anni, voce naturale e calda, registro medio-basso, timbro morbido. Parla in modo colloquiale e rilassato, come una brava insegnante che spiega qualcosa a un collega seduto accanto: intonazione varia e spontanea, piccole pause, enfasi sulle parole che contano, un leggero sorriso. Non recita e non urla.',
 'm': 'Un uomo italiano di 45 anni, voce naturale e calda, registro baritonale basso, timbro morbido. Parla in modo colloquiale e rilassato, come un bravo insegnante che spiega qualcosa a un collega seduto accanto: intonazione varia e spontanea, piccole pause, enfasi sulle parole che contano, un leggero sorriso. Non recita e non urla.'}
PROVA = 'Ciao! Oggi vediamo insieme una cosa davvero utile. Sai come si crea un menu a tendina? È più semplice di quanto pensi: bastano pochi passaggi, e il gioco è fatto!'
B = torchaudio.pipelines.VOXPOPULI_ASR_BASE_10K_IT; asr, LAB = B.get_model(), B.get_labels(); DIZ = {c: i for i, c in enumerate(LAB)}
def piatto(z): return re.sub('[^a-z]', '', unicodedata.normalize('NFD', z.lower())).replace('excel', 'exel')
def ascolta(x, sr):
    with torch.inference_mode(): return torch.log_softmax(asr(torchaudio.functional.resample(torch.tensor(x, dtype=torch.float32)[None], sr, B.sample_rate))[0][0], -1)
def capito(e, t):
    h = ''.join(LAB[i] for i in e.argmax(-1).unique_consecutive().tolist() if i).replace('|', ' ').lower(); return difflib.SequenceMatcher(None, piatto(t), piatto(h), autojunk=False).ratio(), h
def melodia(x, sr):  # quanto si muove l'intonazione, in semitoni
    f = torchaudio.functional.detect_pitch_frequency(torch.tensor(x, dtype=torch.float32)[None], sr)[0]; f = f[(f > 70) & (f < 420)]; s = 12*torch.log2(f/f.median()); return float(f.median()), float(s[s.abs() < 12].std())
def inizi(e, frasi, dur):
    """Allinea le lettere all'audio e restituisce l'istante d'inizio di ogni frase"""
    let, testa = [], []
    for t in frasi:
        testa.append(len(let)); z = unicodedata.normalize('NFC', t.lower())
        let += [DIZ[c] for c in (k if k in DIZ else unicodedata.normalize('NFD', k)[0] for k in z) if c in DIZ and c not in '|-']
    al, _ = torchaudio.functional.forced_align(e[None], torch.tensor([let]), blank=0)
    sp = torchaudio.functional.merge_tokens(al[0], torch.ones_like(al[0], dtype=torch.float32)); return [round(max(0, sp[i].start/e.shape[0]*dur - .06), 2) if k else 0 for k, i in enumerate(testa)]
def modello(d): return Qwen3TTSModel.from_pretrained(d, device_map='cpu', dtype=torch.bfloat16, attn_implementation='sdpa')
def rifila(x, sr): q = np.where(abs(x) > .012*max(.3, abs(x).max()))[0]; return x[max(0, q[0]-int(.03*sr)):q[-1]+int(.12*sr)]

if __name__ == '__main__':
    fare, v, dove, *scelti = sys.argv[1:]; RIF = QUI/'riferimento'; RIF.mkdir(exist_ok=True); m = modello(dove)
    if fare == 'prepara':
        for s in scelti or ('1', '2', '3', '4'):
            torch.manual_seed(int(s)); k = time.time(); w, sr = m.generate_voice_design(text=PROVA, language='Italian', instruct=STILE[v]); x = rifila(w[0], sr); sf.write(RIF/f'{v}{s}.wav', x, sr)
            print(v, s, f'{len(x)/sr:.1f}s in {time.time()-k:.0f}s capito {capito(ascolta(x, sr), PROVA)[0]:.2f} tono %.0f Hz, melodia %.1f' % melodia(x, sr), flush=True)
    else:
        A = QUI.parent/'docs/audio'/v; A.mkdir(parents=True, exist_ok=True); J = QUI/'tempi'/v; J.mkdir(parents=True, exist_ok=True)
        rif = m.create_voice_clone_prompt(ref_audio=str(RIF/f'{v}.wav'), ref_text=PROVA)
        lavori = []
        for q in scelti or TESTI: s, _, solo = q.partition(':'); lavori += [(s, i) for i in range(1, len(TESTI[s])+1) if not solo or i == int(solo)]
        testo = lambda s, i: ' '.join(TESTI[s][i-1]).replace('’', "'")
        meglio, manca = {}, sorted(lavori, key=lambda l: len(testo(*l)))
        for prova in range(4):  # a gruppi: con la CPU è molto più rapido
            for g in range(0, len(manca), 6):
                grp = manca[g:g+6]; tt = [testo(*l) for l in grp]; torch.manual_seed(1000*prova+g); k = time.time()
                w, sr = m.generate_voice_clone(text=tt, language=['Italian']*len(tt), voice_clone_prompt=rif*len(tt), max_new_tokens=int(12*(3+len(tt[-1])/9)))
                for l, t, x in zip(grp, tt, w):
                    x = rifila(x, sr); e = ascolta(x, sr); r, h = capito(e, t); hz, mel = melodia(x, sr)
                    print(f'{v} {l[0]}-{l[1]} {len(x)/sr:.1f}s ({time.time()-k:.0f}s) capito {r:.2f} tono {hz:.0f} melodia {mel:.1f}' + ('' if r >= .955 else f'\n   -> {h}'), flush=True)
                    if l not in meglio or r > meglio[l][0]: meglio[l] = (r, x, e)
            manca = [l for l in manca if meglio[l][0] < .955]
            if not manca: break
        for s in dict.fromkeys(l[0] for l in lavori):
            j = J/f'{s}.json'; out = json.loads(j.read_text()) if j.exists() else [None]*len(TESTI[s]); out += [None]*(len(TESTI[s])-len(out))
            for (_, i), (_, x, e) in ((l, b) for l, b in meglio.items() if l[0] == s):
                with tempfile.NamedTemporaryFile(suffix='.wav') as w:
                    sf.write(w.name, x, sr); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w.name, '-af', 'highpass=f=70,loudnorm=I=-17:TP=-2:LRA=9', '-ar', '44100', '-ac', '1', '-b:a', '72k', str(A/f'{s}-{i}.mp3')], check=True)
                out[i-1] = {'d': round(len(x)/sr, 2), 'f': inizi(e, TESTI[s][i-1], len(x)/sr)}
            j.write_text(json.dumps(out))
