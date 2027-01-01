"""Riunisce i tempi della voce in docs/audio/tempi.js (lo legge docs/matita.js)."""
import json, pathlib
Q = pathlib.Path(__file__).resolve().parent
(Q.parent/'docs/audio/tempi.js').write_text('// Generato da voce/unisci.py: durata (d) e inizio delle frasi (f) di ogni passo, in secondi\nconst TEMPI = ' + json.dumps({f.stem: json.loads(f.read_text()) for f in sorted((Q/'tempi').glob('*.json'))}) + ';\n')
