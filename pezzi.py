"""Mattoni con cui si scrivono gli argomenti (cartella contenuti/). Tutti restituiscono HTML."""
from html import escape as e
import re

def testo(s):
    """Testo semplice: `formula`, **grassetto**, [[Tasto]]"""
    s = e(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    return re.sub(r'\[\[([^\]]+)\]\]', r'<kbd>\1</kbd>', s)

def p(s): return f'<p>{testo(s)}</p>'
def h(s): return f'<h3>{testo(s)}</h3>'

def dove(*vie):
    """Dove si trova: ogni via è (che cosa, 'Scheda > Gruppo > Comando')"""
    r = ''.join(f'<li><span>{testo(c)}</span><span class="via">' + '<i>›</i>'.join(f'<b>{e(x.strip())}</b>' for x in v.split('>')) + '</span></li>' for c, v in vie)
    return f'<div class="dove"><h4>Dove si trova</h4><ul>{r}</ul></div>'

def sintassi(nome, args, in_parole):
    """args: lista di (nome argomento, spiegazione). Un argomento facoltativo sta tra [ ]"""
    f = '<i>;</i> '.join(f'<span class="a{i%3}">{e(a)}</span>' for i, (a, _) in enumerate(args))
    d = ''.join(f'<li><span class="a{i%3}">{e(a)}</span><span>{testo(s)}</span></li>' for i, (a, s) in enumerate(args))
    return f'<div class="sint"><p class="f">={e(nome)}({f})</p><ul>{d}</ul><p class="parole">{testo(in_parole)}</p></div>'

def foglio(righe, colonne='ABCDEFGH', barra=None, prima=1, nota=None, classe=''):
    """Un pezzo di foglio Excel. righe: liste di celle; prefissi: '#' intestazione, '=' risultato,
    '!' cella da notare, '~' riga colorata, 'x' + spazio errore. barra: (cella, formula)"""
    n = max(len(r) for r in righe)
    out = f'<figure class="foglio {classe}">'
    if barra: out += f'<p class="barra"><b>{e(barra[0])}</b><i>fx</i><code>{e(barra[1])}</code></p>'
    out += '<div class="scroll"><table><thead><tr><th></th>' + ''.join(f'<th>{c}</th>' for c in colonne[:n]) + '</tr></thead><tbody>'
    K = {'#': 'int', '=': 'ris', '!': 'nota', '~': 'col', 'x': 'err'}
    for i, r in enumerate(righe):
        out += f'<tr><th>{prima+i}</th>'
        for c in r + [''] * (n - len(r)):
            k = ''
            if c[:1] in K and (c[0] != 'x' or c[1:2] == ' '): k, c = K[c[0]], c[1:].strip()
            num = re.fullmatch(r'[\d.,]+( ?[€%])?', c)
            out += f'<td class="{k}{" n" if num else ""}">{testo(c)}</td>'
        out += '</tr>'
    out += '</tbody></table></div>'
    return out + (f'<figcaption>{testo(nota)}</figcaption>' if nota else '') + '</figure>'

def due(a, b): return f'<div class="due"><div>{a}</div><div>{b}</div></div>'

def passi(titolo, *s): return f'<div class="passi"><h4>{testo(titolo)}</h4><ol>' + ''.join(f'<li>{testo(x)}</li>' for x in s) + '</ol></div>'

def tabella(testa, *righe):
    return '<div class="tab"><table><thead><tr>' + ''.join(f'<th>{testo(x)}</th>' for x in testa) + '</tr></thead><tbody>' + \
        ''.join('<tr>' + ''.join(f'<td>{testo(x)}</td>' for x in r) + '</tr>' for r in righe) + '</tbody></table></div>'

def errori(*s): return '<div class="err-box"><h4>Se non funziona</h4><ul>' + ''.join(f'<li>{testo(x)}</li>' for x in s) + '</ul></div>'
def ricorda(s): return f'<p class="ricorda">{testo(s)}</p>'

def animazione(scena, titolo, *passi):
    """Animazione a matita (docs/scene.js) con i suoi passi scritti accanto: (titolo breve, spiegazione).
    Il numero di passi deve essere quello del copione con lo stesso nome."""
    li = ''.join(f'<li><button type="button">{testo(t)}</button><p>{testo(s)}</p></li>' for t, s in passi)
    return f'''<div class="anim" data-scena="{scena}"><h4>{testo(titolo)}</h4><div class="palco"><div class="quadro"><div class="carta"><canvas role="img" aria-label="Animazione: {e(titolo)}. I passi sono descritti nel testo."></canvas><button type="button" class="copertina"><span>Guarda e ascolta</span></button></div>
<p class="dida" aria-hidden="true"></p><div class="comandi"><button type="button" class="prec" aria-label="Passo precedente">‹</button><button type="button" class="vai">Avvia</button><button type="button" class="succ" aria-label="Passo successivo">›</button><input type="range" class="avanz" min="0" max="1000" step="any" value="0" aria-label="Posizione nell’animazione"></div><div class="suoni"><button type="button" class="intero">Schermo intero</button><button type="button" data-suono="voce" aria-pressed="true">Voce</button><button type="button" data-suono="musica" aria-pressed="true">Musica</button></div></div><ol class="copione">{li}</ol></div><div class="striscia"></div></div>'''
