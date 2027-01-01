# Appunti di Excel

Appunti di ripasso su Excel in italiano: sintassi, esempi ed errori comuni, con un PDF per ogni argomento.

**Pagina:** https://pesdrum.github.io/appunti-excel/

## Come si aggiorna

- Ogni argomento è un file in `contenuti/`. L'ordine dei file è l'ordine del menu. In `contenuti/da_rifare/` ci sono gli argomenti della prima versione, fuori dalla pagina finché non vengono rifatti con le animazioni.
- `python3 build.py` rigenera la pagina e i PDF in `docs/`. Servono Python e Playwright per Node.
- Le animazioni sono disegnate dal browser, senza video: `docs/matita.js` è il motore (tratto a matita, tempi, comandi), `docs/scene.js` contiene la finestra di Excel e i copioni. I testi dei passi stanno in `contenuti/`, con `animazione(...)`: il numero di passi deve coincidere con quello del copione. Nei PDF ogni passo diventa un fotogramma.
- La voce: i testi sono in `voce/testi.py`; `voce/registra.py` li registra (`f` femminile, `m` maschile, anche un passo solo: `scena:passo`), poi `python3 voce/unisci.py` aggiorna i tempi. Voci sintetiche create con Qwen3-TTS (licenza Apache 2.0), modello non incluso qui. Se in `voce/tempi/` c'è una sola voce, il pulsante per scegliere sparisce. Il sottofondo è composto da `voce/musica.py`, senza campioni esterni.
- `python3 build.py --anteprima CARTELLA --solo se,convalida` prepara una copia di prova con i soli argomenti indicati.
- GitHub Pages pubblica la cartella `docs/` del ramo `main`.

Caratteri: Libre Franklin, IBM Plex Mono e Patrick Hand, licenza SIL Open Font (testi in `docs/fonts/`).
