"""Riunisce i tempi della voce in docs/audio/tempi.js (lo legge docs/matita.js). Una cartella in voce/tempi/ = una voce: f femminile, m maschile.
Se le voci sono più di una, sotto le animazioni compare il pulsante per scegliere."""
import json, pathlib
Q = pathlib.Path(__file__).resolve().parent
(Q.parent/'docs/audio/tempi.js').write_text('// Generato da voce/unisci.py. Per ogni voce e animazione: durata (d) e inizio delle frasi (f) di ogni passo, in secondi\nconst TEMPI = ' + json.dumps({v.name: {f.stem: json.loads(f.read_text()) for f in sorted(v.glob('*.json'))} for v in sorted((Q/'tempi').iterdir())}) + ';\n')
