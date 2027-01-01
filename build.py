"""Costruisce il sito degli appunti.  python3 build.py   -> docs/index.html e docs/pdf/*.pdf
Un argomento = un file in contenuti/ (l'ordine alfabetico dei file è l'ordine del menu).
Opzione --anteprima CARTELLA: copia senza pulsanti PDF, per la pagina di prova su claude.ai.
Opzione --solo id,id: nell'anteprima, soltanto questi argomenti."""
import sys, importlib.util, pathlib, shutil, subprocess
QUI = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(QUI)); sys.dont_write_bytecode = True
from html import escape as e
arg = []
for f in sorted((QUI/'contenuti').glob('*.py')):
    s = importlib.util.spec_from_file_location(f.stem, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); arg.append(m)
if '--solo' in sys.argv:
    assert '--anteprima' in sys.argv, '--solo vale solo per l\'anteprima'
    arg = [m for m in arg if m.id in sys.argv[sys.argv.index('--solo')+1].split(',')]

def pagina(pdf=True):
    b = lambda nome, t: f'<a class="pdf" href="pdf/{nome}.pdf" download>{t}</a>' if pdf else ''
    nav = '<a href="#inizio">Indice</a>' + ''.join(f'<a href="#{m.id}">{e(m.menu)}</a>' for m in arg)
    cerca = '' if pdf else f'''<meta name="claude:search" content="Appunti di Excel in italiano, con animazioni disegnate a matite colorate. Argomenti: {e(', '.join(m.menu for m in arg))}. Si sceglie un argomento dal menu, si guarda l’animazione narrata da una voce, con un leggero sottofondo musicale, e si leggono accanto sintassi, posizione del comando, esempi ed errori comuni.">\n'''
    righe = [(m, fn, che) for m in arg for fn, che in m.indice]
    ind = ''.join(f'<tr><th>{i}</th><td class="fn"><a href="#{m.id}">{e(fn)}</a></td><td><a href="#{m.id}" tabindex="-1">{e(che)}</a></td></tr>' for i, (m, fn, che) in enumerate(righe, 2))
    sez = ''.join(f'<section id="{m.id}" class="arg-s" data-menu="{e(m.menu)}" hidden><div class="w"><header class="apre"><div><h2>{e(m.titolo)}</h2><p class="idea">{e(m.idea)}</p></div>{b("Excel_"+m.id, "Scarica il PDF")}</header>{"".join(m.corpo)}</div></section>' for m in arg)
    return f'''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>Appunti di Excel</title>
{cerca}<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Sintassi, esempi ed errori comuni delle funzioni di Excel, in italiano.">
<link rel="stylesheet" href="stile.css"></head><body>
<div class="testa"><div class="w"><a class="nome" href="#inizio">Appunti di Excel</a></div></div>
<nav aria-label="Argomenti"><div class="w">{nav}</div></nav>
<main><section id="inizio"><div class="w"><header class="apre"><div><h1>Che cosa ti serve ricordare?</h1><p class="idea">Scegli una funzione: trovi sintassi, posizione nel menu, esempi e casi particolari.</p></div>{b("Excel_appunti_completi", "Scarica tutto in PDF")}</header>
<figure class="foglio indice"><table><thead><tr><th></th><th>A</th><th>B</th></tr></thead><tbody><tr><th>1</th><td class="int">Funzione o comando</td><td class="int">A che cosa serve</td></tr>{ind}</tbody></table></figure></div></section>
{sez}</main><footer><div class="w">Excel per Microsoft 365 in italiano. Gli argomenti delle funzioni si separano con il punto e virgola. La voce delle animazioni è generata dal computer.</div></footer>
<script src="audio/tempi.js"></script><script src="matita.js"></script><script src="scene.js"></script><script src="pagina.js"></script></body></html>'''

if '--anteprima' in sys.argv:
    d = pathlib.Path(sys.argv[sys.argv.index('--anteprima')+1]); shutil.copytree(QUI/'docs', d, dirs_exist_ok=True, ignore=shutil.ignore_patterns('pdf'))
    (d/'index.html').write_text(pagina(False)); sys.exit()
(QUI/'docs/index.html').write_text(pagina()); (QUI/'docs/.nojekyll').touch(); (QUI/'docs/pdf').mkdir(exist_ok=True)
subprocess.run(['node', str(QUI/'pdf.js'), str(QUI/'docs')] + [f'{m.id}|{m.menu}' for m in arg], check=True)
