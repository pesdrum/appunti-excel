// Le scene: la finestra di Excel disegnata a matita e i copioni delle animazioni.
// Ogni animazione ha tanti passi quante sono le voci <li> del testo accanto (contenuti/*.py).
{
const L = 'ABCDEFGH', RIGA = 38, Y0 = 208, X0 = 62;

/* ---------- icone della barra multifunzione ---------- */
const ICONE = {
  griglia(f, x, y, c = 'blu') { f.riq(x, y, 34, 28, {c, uno: 1}); f.linea(x, y + 9, x + 34, y + 9, {c, uno: 1}); f.linea(x + 12, y, x + 12, y + 28, {c, uno: 1}); f.tratti(x, y, 34, 9, c, {a: .6}); },
  libro(f, x, y, c, s) { f.bianco(x + 3, y, 30, 32); f.tratti(x + 3, y, 30, 32, c, {a: .75}); f.riq(x + 3, y, 30, 32, {uno: 1}); f.linea(x + 9, y, x + 9, y + 32, {uno: 1, w: 1.5}); if (s) { f.g.fillStyle = Matita.C.carta; f.g.fillRect(x + 13, y + 6, 17, 20); f.testo(s, x + 21.5, y + 17, {s: 19, al: 'c', b: 1}); } },
  fx(f, x, y) { f.testo('fx', x + 17, y + 15, {s: 34, al: 'c', c: 'blu', b: 1}); },
  somma(f, x, y) { for (const q of [[28,3,7,3],[7,3,19,16],[19,16,7,29],[7,29,28,29]]) f.linea(x + q[0], y + q[1], x + q[2], y + q[3], {c: 'arancio', w: 3.4}); },
  etichetta(f, x, y, c = 'arancio') { f.poli([[x, y + 15], [x + 11, y + 3], [x + 35, y + 3], [x + 35, y + 27], [x + 11, y + 27]], c); f.giro(x + 11, y + 13, 1, 1, 1, 'nero', 1.5); },
  ordina(f, x, y) { f.testo('A', x + 9, y + 7, {s: 19, al: 'c', c: 'blu', b: 1}); f.testo('Z', x + 9, y + 25, {s: 19, al: 'c', c: 'rosso', b: 1}); freccia(f, x + 27, y + 2, x + 27, y + 29); },
  filtro(f, x, y) { f.poli([[x + 2, y + 2], [x + 34, y + 2], [x + 21, y + 16], [x + 21, y + 31], [x + 15, y + 27], [x + 15, y + 16]], 'cielo'); },
  colonne(f, x, y) { f.riq(x + 1, y + 2, 14, 27, {uno: 1}); f.riq(x + 20, y + 2, 14, 27, {uno: 1}); for (const k of [9, 16, 23]) { f.linea(x + 4, y + k, x + 12, y + k, {c: 'blu', uno: 1}); f.linea(x + 23, y + k, x + 31, y + k, {c: 'blu', uno: 1}); } },
  doppi(f, x, y) { f.riq(x + 1, y + 1, 20, 24, {uno: 1}); f.bianco(x + 11, y + 7, 22, 24); f.tratti(x + 11, y + 7, 22, 24, 'pesca'); f.riq(x + 11, y + 7, 22, 24, {uno: 1}); },
  convalida(f, x, y) { f.riq(x, y + 2, 25, 12, {uno: 1}); f.riq(x, y + 18, 25, 12, {uno: 1}); spunta(f, x + 20, y + 7, 'verde'); f.giro(x + 29, y + 24, 1, 1, .9, 'rosso', 3); f.linea(x + 23, y + 30, x + 35, y + 18, {c: 'rosso', w: 2.6, uno: 1}); },
  foglio(f, x, y) { f.riq(x + 5, y, 24, 30, {uno: 1}); for (const k of [8, 15, 22]) f.linea(x + 10, y + k, x + 24, y + k, {c: 'grigio', uno: 1}); },
};
function freccia(f, x1, y1, x2, y2, o = {}) { const a = Math.atan2(y2 - y1, x2 - x1), d = o.d || 9; o = {w: 2.4, uno: 1, ...o}; f.linea(x1, y1, x2, y2, o); f.linea(x2, y2, x2 - Math.cos(a - .5) * d, y2 - Math.sin(a - .5) * d, o); f.linea(x2, y2, x2 - Math.cos(a + .5) * d, y2 - Math.sin(a + .5) * d, o); }
function spunta(f, x, y, c, k = 1) { f.linea(x, y, x + 5 * k, y + 6 * k, {c, w: 3.5, uno: 1}); f.linea(x + 5 * k, y + 6 * k, x + 15 * k, y - 8 * k, {c, w: 3.5, uno: 1}); }
function giu(f, x, y, c = 'nero', k = 5) { f.linea(x - k, y - k / 2, x, y + k / 2, {c, w: 2.3, uno: 1, j: .4}); f.linea(x, y + k / 2, x + k, y - k / 2, {c, w: 2.3, uno: 1, j: .4}); }

const SCHEDE = ['File', 'Home', 'Inserisci', 'Layout di pagina', 'Formule', 'Dati', 'Revisione', 'Visualizza'];
// [nome, righe, icona, larghezza, freccina, argomenti dell'icona]
const NASTRO = {
  Home: [['Appunti', [['Incolla', ['Incolla'], 'foglio', 76]]], ['Carattere', [['Car', ['Carattere'], 'libro', 92, 0, 'pesca', 'A']]], ['Numeri', [['Num', ['Formato', 'numero'], 'libro', 90, 0, 'cielo', '%']]], ['Stili', [['Cond', ['Formattazione', 'condizionale'], 'griglia', 124, 0, 'rosso'], ['Tab', ['Formatta', 'come tabella'], 'griglia', 118]]], ['Modifica', [['Filtra', ['Ordina', 'e filtra'], 'filtro', 80], ['Trova', ['Trova'], 'foglio', 70]]]],
  Formule: [['Libreria di funzioni', [['InsF', ['Inserisci', 'funzione'], 'fx', 88], ['Somma', ['Somma', 'automatica'], 'somma', 98], ['Logiche', ['Logiche'], 'libro', 84, 1, 'giallo', '?'], ['Testo', ['Testo'], 'libro', 70, 1, 'cielo', 'A'], ['DataOra', ['Data', 'e ora'], 'libro', 70, 0, 'pesca', '7'], ['Ricerca', ['Ricerca e', 'riferimento'], 'libro', 100, 0, 'rosa', '=']]], ['Nomi definiti', [['Gestione', ['Gestione', 'nomi'], 'etichetta', 84, 0, 'cielo'], ['Definisci', ['Definisci', 'nome'], 'etichetta', 84]]]],
  Dati: [['Recupera e trasforma', [['Recupera', ['Recupera', 'dati'], 'griglia', 92, 0, 'verde'], ['Aggiorna', ['Aggiorna', 'tutti'], 'foglio', 84]]], ['Ordina e filtra', [['Ordina', ['Ordina'], 'ordina', 74], ['Filtro', ['Filtro'], 'filtro', 72]]], ['Strumenti dati', [['Testocol', ['Testo in', 'colonne'], 'colonne', 86], ['Dup', ['Rimuovi', 'duplicati'], 'doppi', 90], ['Convalida', ['Convalida', 'dati'], 'convalida', 98]]]],
};

function casella(s, rif) { const m = /^([A-H])(\d+)$/.exec(rif), c = L.indexOf(m[1]), r = +m[2] - 1; let x = X0; for (let i = 0; i < c; i++) x += s.larghe[i]; return [x, Y0 + r * RIGA, s.larghe[c], RIGA]; }
function zona(s, a) { const [p, q = p] = a.split(':'), A = casella(s, p), B = casella(s, q); return [A[0], A[1], B[0] + B[2] - A[0], B[1] + B[3] - A[1]]; }

function excel(f, s) {
  const P = f.pos;
  f.pieno(20, 12, 920, 30, 'verde'); f.testo(s.file + '  ·  Excel', 480, 28, {al: 'c', c: '#fff', s: 20});
  for (const [i, d] of [[0, 0], [1, 0], [2, 0]]) { const x = 852 + i * 30; if (i === 0) f.linea(x, 30, x + 12, 30, {c: '#fff', uno: 1}); if (i === 1) f.riq(x, 21, 12, 11, {c: '#fff', uno: 1, j: .5}); if (i === 2) { f.linea(x, 21, x + 12, 33, {c: '#fff', uno: 1}); f.linea(x + 12, 21, x, 33, {c: '#fff', uno: 1}); } }
  // schede
  let x = 34;
  for (const n of SCHEDE) { const w = f.largo(n, 20), on = s.scheda === n; if (on) { f.tratti(x - 7, 45, w + 14, 25, 'giallo', {a: .55}); f.linea(x - 6, 71, x + w + 6, 71, {c: 'verde', w: 4}); } f.testo(n, x, 58, {s: 20, b: on, c: on ? 'verde' : 'nero'}); P['scheda:' + n] = [x - 5, 46, w + 10, 24]; x += w + 27; }
  // barra multifunzione
  f.linea(20, 75, 940, 75, {c: 'grigio', uno: 1}); x = 30;
  for (const [g, bs] of NASTRO[s.scheda]) {
    const xi = x;
    for (const [id, righe, ic, w, fr, ...a] of bs) { if (s.premuto === id) f.tratti(x, 79, w, 70, 'giallo', {a: .7}); ICONE[ic](f, x + w / 2 - 17, 82, ...a); righe.forEach((t, i) => f.testo(t, x + w / 2 - (fr ? 6 : 0), 125 + i * 16, {al: 'c', s: 17})); if (fr) giu(f, x + w / 2 + f.largo(righe[0], 17) / 2 + 4, 126); P['b:' + id] = [x + 4, 80, w - 8, righe.length > 1 ? 68 : 54]; x += w; }
    f.testo(g, (xi + x) / 2, 156, {al: 'c', s: 14.5, c: '#6b7078'}); f.linea(x + 5, 82, x + 5, 161, {c: 'chiaro', uno: 1}); x += 12;
  }
  f.linea(20, 165, 940, 165, {c: 'grigio', uno: 1});
  // casella nome e barra della formula
  f.riq(26, 168, 122, 22, {c: 'grigio', uno: 1, j: .5}); f.testo(s.nome, 33, 180, {s: 18}); P.nome = [26, 168, 122, 22]; if (s.nomeOn) f.tratti(26, 168, 122, 22, 'giallo', {a: .45});
  f.testo('fx', 156, 180, {s: 19, c: 'blu', b: 1}); f.riq(180, 168, 756, 22, {c: 'grigio', uno: 1, j: .5}); f.testo(s.barra, 188, 180, {s: 18}); P.barra = [180, 168, Math.max(80, f.largo(s.barra, 18) + 16), 22];
  // griglia
  const nr = 8, tot = s.larghe.reduce((a, b) => a + b), yb = Y0 + nr * RIGA, yt = Y0 - 16;
  f.tratti(26, yt, 36 + tot, 16, 'chiaro', {a: .55}); f.tratti(26, Y0, 36, nr * RIGA, 'chiaro', {a: .55});
  x = X0; s.larghe.forEach((w, i) => { f.testo(L[i], x + w / 2, yt + 9, {al: 'c', s: 16, c: '#555b64'}); f.linea(x, yt, x, yb, {c: 'chiaro', uno: 1, w: 1.5}); x += w; }); f.linea(x, yt, x, yb, {c: 'chiaro', uno: 1, w: 1.5});
  for (let r = 0; r <= nr; r++) { f.linea(26, Y0 + r * RIGA, X0 + tot, Y0 + r * RIGA, {c: 'chiaro', uno: 1, w: 1.5}); if (r < nr) f.testo(r + 1, 44, Y0 + r * RIGA + 20, {al: 'c', s: 16, c: '#555b64'}); }
  const Z = s.fogli[s.foglio], CE = s.celle[Z];
  if (s.sel) { const q = zona(s, s.sel); if (s.sel.includes(':')) f.tratti(...q, 'cielo', {a: .33, sp: 7}); P.sel = q; P.maniglia = [q[0] + q[2] - 4, q[1] + q[3] - 4, 8, 8]; }
  for (const k in CE) {
    const q = casella(s, k), v = CE[k], t = typeof v === 'string' ? v : v.t, ty = v.k;
    if (ty === 'int') f.pieno(q[0] + 1, q[1] + 1, q[2] - 2, q[3] - 2, 'blu'); if (ty === 'ris') f.tratti(q[0] + 2, q[1] + 2, q[2] - 4, q[3] - 4, 'pesca', {a: .6});
    if (ty === 'nota') f.tratti(q[0] + 2, q[1] + 2, q[2] - 4, q[3] - 4, 'giallo', {a: .65});
    const num = /^\d+$/.test(t); f.testo(t, num ? q[0] + q[2] - 12 : q[0] + 10, q[1] + 20, {al: num ? 'd' : '', c: ty === 'int' ? '#fff' : 'nero'}); P['testo:' + k] = [num ? q[0] + q[2] - 18 - f.largo(t) : q[0] + 8, q[1] + 6, f.largo(t) + 6, 26];
  }
  for (let c = 0; c < s.larghe.length; c++) for (let r = 1; r <= nr; r++) P[L[c] + r] = casella(s, L[c] + r);
  if (s.sel) { const q = P.sel; f.riq(...q, {c: 'verde', w: 3.6}); f.g.fillStyle = Matita.C.verde; if (f.lim > f.usato) f.g.fillRect(q[0] + q[2] - 4, q[1] + q[3] - 4, 8, 8); }
  // schede dei fogli
  f.linea(20, 530, 940, 530, {c: 'grigio', uno: 1}); x = 62; s.fogli.forEach((n, i) => { const w = f.largo(n, 19) + 30, on = i === s.foglio; if (on) f.tratti(x, 533, w, 27, 'verde', {a: .28}); f.linea(x, 531, x + 5, 561, {c: 'grigio', uno: 1}); f.linea(x + 5, 561, x + w - 5, 561, {c: on ? 'verde' : 'grigio', uno: !on, w: on ? 4 : 2}); f.linea(x + w - 5, 561, x + w, 531, {c: 'grigio', uno: 1}); f.testo(n, x + w / 2, 547, {al: 'c', s: 19, b: on}); P['foglio:' + n] = [x + 3, 533, w - 6, 26]; x += w + 4; });
  f.riq(20, 12, 920, 560, {w: 2.8});
  // menu a tendina della cella
  if (s.frec) { const q = casella(s, s.frec), b = [q[0] + q[2] + 2, q[1] + 6, 25, 26]; f.bianco(...b); f.tratti(...b, 'chiaro', {a: .6}); f.riq(...b, {uno: 1}); giu(f, b[0] + 12.5, b[1] + 13); P.frec = b;
    if (s.tendina) { const e = s.tendina, h = e.length * 30 + 6, t = [q[0], q[1] + q[3] + 2, q[2] + 27, h]; f.bianco(...t); e.forEach((v, i) => { const r = [t[0], t[1] + 3 + i * 30, t[2], 30]; if (s.voce === v) f.tratti(r[0] + 2, r[1], r[2] - 4, 30, 'cielo', {a: .7}); f.testo(v, r[0] + 10, r[1] + 16); P['voce:' + v] = r; }); f.riq(...t); P.tendina = t; } }
  if (s.nota) { const q = casella(s, s.nota.c), w = Math.max(f.largo(s.nota.t, 19), f.largo(s.nota.x, 18)) + 24, t = [q[0] + 46, q[1] + q[3] + 9, w, 58]; f.tratti(t[0] + 5, t[1] + 5, w, 58, 'grigio', {a: .4}); f.bianco(...t); f.tratti(...t, 'giallo', {a: .42}); f.riq(...t, {uno: 1}); f.testo(s.nota.t, t[0] + 12, t[1] + 19, {s: 19, b: 1}); f.testo(s.nota.x, t[0] + 12, t[1] + 42, {s: 18}); P.nota = t; }
  if (s.menu) { const b = P['b:' + s.menu.da], n = s.menu.voci, t = [b[0], 150, 176, n.length * 27 + 8]; f.bianco(...t); n.forEach((v, i) => { const r = [t[0], 154 + i * 27, 176, 27]; if (s.menu.su === v) f.tratti(r[0] + 2, r[1], 172, 27, 'giallo', {a: .7}); f.testo(v, r[0] + 14, r[1] + 14, {s: 20}); P['menu:' + v] = r; }); f.riq(...t); P.menu = t; }
  if (s.fin) finestra(f, s, s.fin);
}

// Le schede Messaggio di input (1) e Messaggio di errore (2) della finestra Convalida dati
function messaggi(f, d, x, y, w) {
  const m = d.msg[d.sch], err = d.sch === 2, xt = err ? x + 176 : x + 18, lt = x + w - 18 - xt;
  spunta(f, x + 20, y + 78, 'verde', .8); f.testo(err ? 'Mostra messaggio di errore' : 'Mostra messaggio di input', x + 42, y + 78, {s: 17});
  if (err) { f.testo('Stile:', x + 18, y + 102, {s: 18}); campo(f, x + 18, y + 113, 142, 'Interruzione', {giu: 1}); const cx = x + 82, cy = y + 172; f.tratti(cx - 15, cy - 15, 30, 30, 'rosso', {a: .3}); f.giro(cx - 10, cy - 10, 20, 20, 1, 'rosso', 3.5); f.linea(cx - 7, cy - 7, cx + 7, cy + 7, {c: 'rosso', w: 4}); f.linea(cx + 7, cy - 7, cx - 7, cy + 7, {c: 'rosso', w: 4}); }
  f.testo('Titolo:', xt, y + 102, {s: 18}); campo(f, xt, y + 113, lt, m[0], {on: d.on === 't', car: 1}); f.pos.titolo = [xt, y + 113, lt, 29];
  f.testo(err ? 'Messaggio di errore:' : 'Messaggio di input:', xt, y + 154, {s: 18}); campo(f, xt, y + 165, lt, m[1], {on: d.on === 'm', car: 1}); f.pos.messaggio = [xt, y + 165, lt, 29];
}
function campo(f, x, y, w, t, o = {}) { f.bianco(x, y, w, 29); if (o.on) f.tratti(x, y, w, 29, 'giallo', {a: .38}); f.riq(x, y, w, 29, {uno: 1, c: o.on ? 'arancio' : 'grigio', w: o.on ? 3 : 2}); const l = f.testo(t, x + 9, y + 15, {s: 20}); if (o.on && o.car) f.linea(x + 11 + l, y + 5, x + 11 + l, y + 24, {uno: 1, j: .2}); if (o.giu) { f.linea(x + w - 26, y, x + w - 26, y + 29, {c: 'grigio', uno: 1}); giu(f, x + w - 13, y + 15); } }
function bottone(f, n, x, y, w, c) { f.bianco(x, y, w, 30); f.tratti(x, y, w, 30, c || 'chiaro', {a: .6}); f.riq(x, y, w, 30, {uno: 1}); f.testo(n, x + w / 2, y + 16, {al: 'c', s: 19}); f.pos['ok:' + n] = [x, y, w, 30]; }
function finestra(f, s, d) {
  const P = f.pos, [x, y, w, h] = d.r; f.tratti(x + 9, y + 9, w, h, 'grigio', {a: .55}); f.bianco(x, y, w, h);
  f.tratti(x, y, w, 30, d.tipo === 'avviso' ? 'rosso' : 'verde', {a: .4}); f.testo(d.titolo, x + 14, y + 16, {b: 1, s: 20}); f.linea(x + w - 24, y + 9, x + w - 12, y + 21, {uno: 1}); f.linea(x + w - 12, y + 9, x + w - 24, y + 21, {uno: 1}); f.linea(x, y + 31, x + w, y + 31, {uno: 1, c: 'grigio'}); f.riq(x, y, w, h, {w: 2.8}); P.fin = d.r;
  if (d.tipo === 'argomenti') {
    f.testo('SE', x + 16, y + 48, {b: 1});
    ['Test', 'Se_vero', 'Se_falso'].forEach((n, i) => { const yy = y + 62 + i * 39; f.testo(n, x + 104, yy + 15, {al: 'd', s: 20, b: d.on === i}); campo(f, x + 114, yy, 196, d.v[i], {on: d.on === i, car: 1}); f.testo('= ' + (d.v[i] && d.on !== i ? d.r1[i] : ''), x + 320, yy + 15, {s: 18, c: '#6b7078'}); P['arg' + i] = [x + 114, yy, 196, 29]; });
    f.testo('Risultato formula =  ' + (d.v[2] && d.on !== 2 ? 'Superato' : ''), x + 16, y + 199, {s: 19}); bottone(f, 'OK', x + w - 184, y + h - 42, 76, 'giallo'); bottone(f, 'Annulla', x + w - 98, y + h - 42, 84);
  }
  if (d.tipo === 'convalida') {
    const qs = d.sch || 0;
    ['Impostazioni', 'Messaggio di input', 'Messaggio di errore'].reduce((a, n, i) => { const l = f.largo(n, 17); f.testo(n, a, y + 47, {s: 17, b: i === qs}); P['sch:' + i] = [a - 4, y + 36, l + 8, 22]; if (i === qs) f.linea(a - 3, y + 59, a + l + 3, y + 59, {c: 'verde', w: 3.6}); return a + l + 20; }, x + 16);
    f.linea(x + 8, y + 62, x + w - 8, y + 62, {c: 'chiaro', uno: 1});
    if (qs) messaggi(f, d, x, y, w); else { f.testo('Consenti:', x + 18, y + 80, {s: 19}); campo(f, x + 18, y + 92, 208, d.consenti, {giu: 1, on: d.on === 'c'}); P.consenti = [x + 18, y + 92, 208, 29];
    spunta(f, x + 242, y + 86, 'verde', .8); f.testo('Ignora celle vuote', x + 262, y + 86, {s: 17});
    if (d.consenti === 'Elenco') { spunta(f, x + 242, y + 112, 'verde', .8); f.testo('Elenco nella cella', x + 262, y + 112, {s: 17}); f.testo('Origine:', x + 18, y + 140, {s: 19}); campo(f, x + 18, y + 152, w - 36, d.origine, {on: d.on === 'o', car: 1}); P.origine = [x + 18, y + 152, w - 36, 29]; } }
    bottone(f, 'Cancella tutto', x + 18, y + h - 42, 120); bottone(f, 'OK', x + w - 184, y + h - 42, 76, 'giallo'); bottone(f, 'Annulla', x + w - 98, y + h - 42, 84);
    if (d.lista) { const t = [x + 18, y + 122, 208, 5 * 26 + 6]; f.bianco(...t); ['Qualsiasi valore', 'Numero intero', 'Decimale', 'Elenco', 'Data'].forEach((v, i) => { const r = [t[0], t[1] + 3 + i * 26, 208, 26]; if (d.su === v) f.tratti(r[0] + 2, r[1], 204, 26, 'cielo', {a: .7}); f.testo(v, r[0] + 10, r[1] + 14, {s: 19}); P['tipo:' + v] = r; }); f.riq(...t); }
  }
  if (d.tipo === 'avviso') {
    const cx = x + 42, cy = y + 74; f.giro(cx - 10, cy - 10, 20, 20, 1, 'rosso', 4); f.linea(cx - 8, cy - 8, cx + 8, cy + 8, {c: 'rosso', w: 4.5}); f.linea(cx + 8, cy - 8, cx - 8, cy + 8, {c: 'rosso', w: 4.5});
    d.righe.forEach((t, i) => f.testo(t, x + 78, y + 60 + i * 25, {s: 20})); bottone(f, 'Riprova', x + w / 2 - 96, y + h - 42, 88, 'giallo'); bottone(f, 'Annulla', x + w / 2 + 8, y + h - 42, 88);
  }
}

const I = t => ({t, k: 'int'}), R = t => ({t, k: 'ris'});
const TUTTO = [6, 0, 948, 584], base = o => ({file: 'Cartella1', scheda: 'Home', sel: 'A1', nome: 'A1', barra: '', fogli: ['Foglio1'], foglio: 0, celle: {}, larghe: [170, 150, 170, 110, 110, 90], anelli: [], penna: [700, 430], scatto: 0, traccia: 1, cam: {l: TUTTO, s: TUTTO}, ...o});
const scene = {};

/* ---------- SE semplice ---------- */
const punti = () => ({A1: I('Nome'), B1: I('Punteggio'), C1: I('Esito'), A2: 'Anna', B2: '82', A3: 'Bruno', B3: '58', A4: 'Carla', B4: '60', A5: 'Dario', B5: '45'});
const FSE = '=SE(B2>=60;"Superato";"Non superato")';
scene['se-semplice'] = {
  base: base({file: 'Punteggi', fogli: ['Foglio1'], celle: {Foglio1: punti()}}), disegna: excel,
  passi: [
    k => k.disegna(2.8).aspetta(.3).cam([20, 130, 620, 388], [20, 150, 520, 420]).frase(1, -.6).clic('C2', s => { s.sel = s.nome = 'C2'; }),
    k => k.cam([20, 0, 700, 438], [200, 0, 420, 420]).cerchia('scheda:Formule').clic('scheda:Formule', s => { s.scheda = 'Formule'; s.anelli = []; }).frase(1, -.3).cerchia('b:Logiche').clic('b:Logiche', s => { s.premuto = 'Logiche'; s.anelli = []; s.menu = {da: 'Logiche', voci: ['E', 'FALSO', 'NON', 'O', 'PIÙ.SE', 'SE', 'SE.ERRORE', 'VERO']}; }).frase(2, .3).va('menu:SE', .9, .3).fa(s => { s.menu.su = 'SE'; }, .5).cerchia('menu:SE').scattaQui().clic('menu:SE', s => { s.anelli = []; s.menu = s.premuto = null; s.barra = '=SE()'; s.celle.Foglio1.C2 = '=SE()'; s.fin = {tipo: 'argomenti', titolo: 'Argomenti funzione', r: [400, 262, 474, 262], v: ['', '', ''], r1: ['VERO', '"Superato"', '"Non superato"'], on: 0}; }, 0, .3),
    k => k.cam([250, 160, 660, 412], [390, 200, 494, 380]).va([650, 372, 0, 0]).aspetta(1).scrivi('B2>=60', (s, t) => { s.fin.v[0] = t; s.barra = `=SE(${t})`; }, 5).frase(1).aspetta(.7),
    k => k.aspetta(.6).clic('arg1', s => { s.fin.on = 1; }, .6, .8).va([740, 420, 0, 0], .3).scrivi('"Superato"', (s, t) => { s.fin.v[1] = t; s.barra = `=SE(B2>=60;${t})`; }, 9).frase(1).clic('arg2', s => { s.fin.on = 2; }, .6, .9).va([760, 450, 0, 0], .3).scrivi('"Non superato"', (s, t) => { s.fin.v[2] = t; s.barra = `=SE(B2>=60;"Superato";${t})`; }, 10).frase(2).fa(s => { s.fin.on = -1; }, .3).aspetta(.6),
    k => k.clic('ok:OK', s => { s.fin = null; s.celle.Foglio1.C2 = R('Superato'); }).cam([20, 130, 620, 388], [20, 150, 520, 420]).frase(1, -2).cerchia('barra', 1).aspetta(.8),
    k => { k.aspetta(.5).clic('maniglia', null, .8, .5, .5); const da = copiaPen(k); [3, 4, 5].forEach((r, i) => k.fa((s, p) => { s.penna = [da[0], da[1] + RIGA * (i + p)]; if (p >= 1) { s.sel = 'C2:C' + r; s.celle.Foglio1['C' + r] = R(['Non superato', 'Superato', 'Non superato'][i]); } }, .5)); k.frase(1, -.2).cerchia('testo:B4').aspetta(.8); },
  ],
};
function copiaPen(k) { return [...k.s.penna]; }

/* ---------- SE annidato: dentro la formula ---------- */
function porte(f, s) {
  if (!s.dentro) return excel(f, s);
  const P = f.pos, G = [['B2>=80', 'Ottimo', 'verde'], ['B2>=60', 'Sufficiente', 'giallo']], X = [96, 390, 684];
  const pezzi = [['=SE(', -1], ['B2>=80', 0], [';', -1], ['"Ottimo"', 1], [';SE(', -1], ['B2>=60', 2], [';', -1], ['"Sufficiente"', 3], [';', -1], ['"Insufficiente"', 4], ['))', -1]], tot = pezzi.reduce((a, p) => a + f.largo(p[0], 35), 0);
  let x = 480 - tot / 2; for (const [t, i] of pezzi) { const w = f.largo(t, 35); if (s.luce === i) f.tratti(x - 3, 116, w + 6, 42, 'giallo', {a: .8}); f.testo(t, x, 138, {s: 35, b: s.luce === i, c: i < 0 ? 'nero' : i % 2 ? '#a34a08' : i === 4 ? '#a34a08' : 'blu'}); P['f' + i] = [x, 118, w, 40]; x += w; }
  f.riq(480 - tot / 2 - 16, 108, tot + 32, 58, {c: 'grigio'});
  f.linea(20, 330, 94, 330, {c: 'grigio', w: 3});
  G.forEach(([t, e, c], i) => {
    const x = X[i]; f.tratti(x, 262, 190, 136, s.accesa === i ? 'giallo' : 'cielo', {a: s.accesa === i ? .55 : .35}); f.riq(x, 262, 190, 136, {w: 3}); f.testo(i ? 'Secondo test' : 'Primo test', x + 95, 284, {al: 'c', s: 19, c: '#555b64'}); f.testo(t, x + 95, 322, {al: 'c', s: 34, b: 1, c: 'blu'}); P['porta' + i] = [x, 262, 190, 136];
    const q = s.esiti[i]; if (q) f.testo(q, x + 95, 368, {al: 'c', s: 30, b: 1, c: q === 'VERO' ? '#23713f' : 'rosso'});
    freccia(f, x + 95, 400, x + 95, 462, {c: 'verde', w: 4, d: 13}); f.testo('VERO', x + 107, 430, {c: '#23713f', s: 20}); freccia(f, x + 192, 330, X[i + 1] - 8, 330, {c: 'rosso', w: 4, d: 13}); f.testo('FALSO', x + 242, 312, {al: 'c', c: 'rosso', s: 20});
    f.tratti(x + 10, 470, 170, 54, c, {a: s.scelto === i ? .6 : .3}); f.riq(x + 10, 470, 170, 54, {w: s.scelto === i ? 4 : 2}); f.testo(e, x + 95, 498, {al: 'c', s: 26, b: s.scelto === i}); P['esito' + i] = [x + 10, 470, 170, 54];
  });
  f.tratti(X[2], 300, 200, 60, 'rosa', {a: s.scelto === 2 ? .9 : .35}); f.riq(X[2], 300, 200, 60, {w: s.scelto === 2 ? 4 : 2}); f.testo('Insufficiente', X[2] + 100, 331, {al: 'c', s: 26, b: s.scelto === 2}); P.esito2 = [X[2], 300, 200, 60];
  if (s.nonval) f.testo('non viene valutato', X[1] + 95, 246, {al: 'c', s: 22, c: '#555b64'});
  if (s.palla) { const [px, py] = s.palla; f.g.save(); f.g.beginPath(); f.g.arc(px, py, 29, 0, 7); f.g.fillStyle = Matita.C.carta; f.g.fill(); f.g.clip(); f.tratti(px - 30, py - 30, 60, 60, 'arancio', {a: .75}); f.g.restore(); f.giro(px - 21, py - 23, 42, 46, 1, 'nero', 2.6); f.g.globalAlpha = .8; f.g.fillStyle = Matita.C.carta; f.g.fillRect(px - 16, py - 14, 32, 28); f.g.globalAlpha = 1; f.testo(s.num, px, py + 1, {al: 'c', s: 28, b: 1}); f.testo(s.chi, px, py - 46, {al: 'c', s: 22}); }
}
const rotola = (k, x, y, d = .8) => { const a = [...k.s.palla]; return k.fa((s, p) => { p = p < .5 ? 2 * p * p : 1 - 2 * (1 - p) ** 2; s.palla = [a[0] + (x - a[0]) * p, a[1] + (y - a[1]) * p - Math.abs(Math.sin(p * 9.42)) * 9 * (1 - p)]; }, d); };
const entra = (k, chi, num) => k.fa(s => { Object.assign(s, {chi, num, palla: [-30, 330], esiti: [], scelto: null, accesa: null, luce: null, nonval: false}); });
const prova = (k, i, v, fr, ant) => { rotola(k, [70, 364][i], 330, .9).fa(s => { s.accesa = i; s.luce = i * 2; }, .6); k.va([[130, 424][i], 345, 0, 0], .5); if (fr != null) k.frase(fr, ant); k.fa(s => { s.esiti[i] = v ? 'VERO' : 'FALSO'; }, .8); return k; };
const TELA = [0, 30, 960, 580];
scene['se-annidato'] = {
  base: base({file: 'Punteggi', celle: {Foglio1: {...punti(), C1: I('Giudizio')}}, larghe: [170, 150, 170, 110, 110, 90], sel: 'C2', nome: 'C2', esiti: [], cam: {l: [20, 130, 620, 388], s: [20, 150, 520, 420]}}), disegna: porte,
  passi: [
    k => { k.va('C2', .5, .8, .8).aspetta(.8); k.scrivi('=SE(B2>=80;"Ottimo";SE(B2>=60;"Sufficiente";"Insufficiente"))', (s, t, on) => { s.barra = t; s.celle.Foglio1.C2 = on ? t.slice(-12) : t.slice(-12); }, 9).va('barra', .6, 1.04, .9).frase(2, -.3); k.scattaQui(); k.fa(s => { s.celle.Foglio1.C2 = R('Ottimo'); }, .9); },
    k => { k.fa(s => { s.dentro = 1; s.cam = {l: TELA, s: TELA}; }).disegna(2).cam(TELA, [0, 200, 420, 340], .9); entra(k, 'Anna', '82'); prova(k, 0, true, 1, -1.9); k.frase(2, 0).fa(s => { s.luce = 1; }); rotola(k, 191, 440, .5); rotola(k, 191, 497, .5).fa(s => { s.scelto = 0; s.palla = [300, 497]; }, .8); k.cerchia('esito0').frase(2, -2.6).fa(s => { s.nonval = true; }).va([520, 262, 0, 0], .6); },
    k => { k.cam(TELA, [0, 200, 420, 340], .5); entra(k, 'Carla', '60'); prova(k, 0, false, 1, 0); k.cam(TELA, [280, 200, 420, 340], .6); rotola(k, 300, 330, .1); prova(k, 1, true, 2, -2.4); k.frase(3, .3).fa(s => { s.luce = 3; }); rotola(k, 485, 440, .5); rotola(k, 485, 497, .5).fa(s => { s.scelto = 1; s.palla = [594, 497]; }, .8); k.cerchia('esito1').aspetta(.5); },
    k => { k.cam(TELA, [0, 200, 420, 340], .5); entra(k, 'Dario', '45'); prova(k, 0, false, 1, -.2); k.cam(TELA, [280, 200, 420, 340], .6); rotola(k, 300, 330, .1); prova(k, 1, false, 2, -.4); k.frase(3, .2).cam(TELA, [540, 170, 420, 340], .6).fa(s => { s.luce = 4; }); rotola(k, 660, 330, .7).fa(s => { s.scelto = 2; s.palla = [784, 405]; s.chi = ''; }, .5); k.cerchia('esito2').aspetta(.8); },
  ],
};

/* ---------- Convalida: elenco scritto in Origine ---------- */
const clienti = () => ({A1: I('Cliente'), B1: I('Stato'), A2: 'Rossi', A3: 'Verdi', A4: 'Neri'});
const FC = [420, 196, 440, 252], VOCI = ['Pagato', 'In attesa', 'Scaduto'];
const trascina = (k, col, da, a) => { k.clic(col + da, s => { s.sel = s.nome = col + da; s.barra = ''; }); const p0 = [...k.s.penna]; k.fa((s, p) => { s.penna = [p0[0], p0[1] + RIGA * (a - da) * p]; s.sel = `${col}${da}:${col}${da + Math.round((a - da) * p)}`; }, .9); return k; };
const apri = (k, a = null, b = 1) => (a == null ? k : k.frase(a)).cerchia('scheda:Dati').clic('scheda:Dati', s => { s.scheda = 'Dati'; s.anelli = []; }).aspetta(.3).frase(b, b === 1 ? -1 : .2).cerchia('b:Convalida').scattaQui().clic('b:Convalida', s => { s.anelli = []; s.fin = {tipo: 'convalida', titolo: 'Convalida dati', r: FC, consenti: 'Qualsiasi valore', origine: ''}; });
const elenco = (k, b = 1) => k.clic('consenti', s => { s.fin.lista = 1; s.fin.on = 'c'; }, .7, .93).frase(b, .4).va('tipo:Elenco', .8, .4).fa(s => { s.fin.su = 'Elenco'; }, .5).cerchia('tipo:Elenco').scattaQui().clic('tipo:Elenco', s => { s.anelli = []; s.fin.lista = 0; s.fin.consenti = 'Elenco'; s.fin.on = ''; }, .2, .4);
const INP = {t: 'Stato del pagamento', x: 'Scegli una voce dal menu.'}, ERR = {t: 'Stato non valido', x: 'Usa solo le voci del menu.'};
const DIA = [[270, 90, 640, 400], [405, 170, 470, 380]], NAS = [[200, 0, 620, 388], [310, 0, 400, 400]], CEL = [[20, 140, 560, 350], [20, 160, 430, 380]];
scene['convalida-elenco'] = {
  base: base({file: 'Pagamenti', fogli: ['Pagamenti'], celle: {Pagamenti: clienti()}}), disegna: excel,
  passi: [
    k => trascina(k.disegna(2.8).aspetta(.3).cam(...CEL).frase(1, -.2), 'B', 2, 4),
    k => apri(k.cam(...NAS)),
    k => elenco(k.cam(...DIA).aspetta(1.6)),
    k => k.clic('origine', s => { s.fin.on = 'o'; }, .7, .7).va([730, 400, 0, 0], .3).scrivi('Pagato;In attesa;Scaduto', (s, t) => { s.fin.origine = t; }, 6).scattaQui().frase(1).clic('ok:OK', s => { s.fin = null; s.frec = 'B2'; s.sel = s.nome = 'B2'; }),
    k => k.cam(...CEL).clic('frec', s => { s.tendina = VOCI; }).frase(1).va('voce:In attesa', .7, .6).fa(s => { s.voce = 'In attesa'; }, .5).scattaQui().clic('voce:In attesa', s => { s.tendina = s.voce = null; s.celle.Pagamenti.B2 = R('In attesa'); s.barra = 'In attesa'; }, .1, .6),
    k => k.clic('B3', s => { s.sel = s.nome = s.frec = 'B3'; s.barra = ''; }).va([350, 330, 0, 0], .3).scrivi('pagata', (s, t) => { s.celle.Pagamenti.B3 = s.barra = t; }, 3).frase(1, 0).cam([180, 130, 660, 412], [270, 190, 440, 400], .7).fa(s => { s.fin = {tipo: 'avviso', titolo: 'Microsoft Excel', r: [290, 330, 400, 172], righe: ['Il valore non rispetta la', 'convalida dati di questa cella.']}; }, .4).va('fin', .6, .86, .7).aspetta(.6).scattaQui().frase(2).va('ok:Riprova', .6, .5, .8).frase(2, -1.9).clic('ok:Annulla', s => { s.fin = null; delete s.celle.Pagamenti.B3; s.barra = ''; }),
    k => { trascina(k.cam(...CEL), 'B', 2, 4); k.fa(s => { s.frec = 'B2'; }).cam(...NAS).clic('b:Convalida', s => { s.fin = {tipo: 'convalida', titolo: 'Convalida dati', r: FC, consenti: 'Elenco', origine: 'Pagato;In attesa;Scaduto', msg: [0, ['', ''], ['', '']]}; }).cam(...DIA).frase(1, -.1).cerchia('sch:1').clic('sch:1', s => { s.anelli = []; s.fin.sch = 1; }).clic('titolo', s => { s.fin.on = 't'; }, .5, .8, .8).scrivi(INP.t, (s, t) => { s.fin.msg[1][0] = t; }, 13).clic('messaggio', s => { s.fin.on = 'm'; }, .5, .85, .8).scrivi(INP.x, (s, t) => { s.fin.msg[1][1] = t; }, 15).scattaQui(); },
    k => k.cerchia('sch:2').clic('sch:2', s => { s.anelli = []; s.fin.sch = 2; s.fin.on = ''; }).aspetta(.8).clic('titolo', s => { s.fin.on = 't'; }, .6, .8, .8).scrivi(ERR.t, (s, t) => { s.fin.msg[2][0] = t; }, 9).frase(1).clic('messaggio', s => { s.fin.on = 'm'; }, .5, .9, .8).scrivi(ERR.x, (s, t) => { s.fin.msg[2][1] = t; }, 13).scattaQui().frase(2).clic('ok:OK', s => { s.fin = null; s.sel = s.nome = s.frec = 'B2'; s.barra = 'In attesa'; }),
    k => k.cam(...CEL).frase(0, -1.4).clic('B3', s => { s.sel = s.nome = s.frec = 'B3'; s.barra = ''; s.nota = {c: 'B3', ...INP}; }).va('nota', .5, .8, 1.05).cerchia('nota').frase(1, .3).togli().va([440, 395, 0, 0], .3).scrivi('pagata', (s, t) => { s.celle.Pagamenti.B3 = s.barra = t; }, 7).cam([180, 130, 660, 412], [270, 190, 440, 400], .6).fa(s => { s.nota = null; s.fin = {tipo: 'avviso', titolo: ERR.t, r: [290, 330, 400, 172], righe: [ERR.x]}; }, .4).va('fin', .6, .86, .7).aspetta(.8).scattaQui(),
  ],
};

/* ---------- Convalida: elenco su un foglio di appoggio, con un nome ---------- */
scene['convalida-nome'] = {
  base: base({file: 'Pagamenti', fogli: ['Pagamenti', 'Elenchi'], celle: {Pagamenti: clienti(), Elenchi: {A1: I('Stato'), A2: 'Pagato', A3: 'In attesa', A4: 'Scaduto'}}, scheda: 'Home'}), disegna: excel,
  passi: [
    k => trascina(k.disegna(2.4).cam([20, 200, 620, 388], [20, 190, 430, 390]).frase(1).cerchia('foglio:Elenchi').clic('foglio:Elenchi', s => { s.foglio = 1; s.anelli = []; s.sel = s.nome = 'A1'; s.barra = 'Stato'; }).frase(2), 'A', 2, 4),
    k => k.cam([14, 140, 500, 312], [14, 150, 340, 300]).cerchia('nome').clic('nome', s => { s.nomeOn = 1; s.nome = ''; s.anelli = []; }).va([142, 196, 0, 0], .3).scrivi('ElencoStati', (s, t) => { s.nome = t; }, 5).frase(1, -.3).fa(s => { s.nomeOn = 0; }, .2).cerchia('nome'),
    k => { k.cam([20, 200, 620, 388], [20, 190, 430, 390]).clic('foglio:Pagamenti', s => { s.foglio = 0; s.sel = s.nome = 'A1'; s.barra = 'Cliente'; }); trascina(k.frase(1), 'B', 2, 4); apri(k.cam(...NAS), 2, 3); },
    k => elenco(k.cam(...DIA), 0).frase(1).clic('origine', s => { s.fin.on = 'o'; }, .7, .7).va([640, 400, 0, 0], .3).scrivi('=ElencoStati', (s, t) => { s.fin.origine = t; }, 5).frase(2).cerchia('origine').scattaQui().frase(3).clic('ok:OK', s => { s.anelli = []; s.fin = null; s.frec = s.sel = s.nome = 'B2'; }),
    k => k.cam(...CEL).clic('frec', s => { s.tendina = VOCI; }).aspetta(.8).scattaQui().frase(1, 0).clic('voce:Scaduto', s => { s.tendina = null; s.celle.Pagamenti.B2 = R('Scaduto'); s.barra = 'Scaduto'; }, .7, .6),
    k => k.cam([20, 200, 620, 388], [20, 190, 430, 390]).clic('foglio:Elenchi', s => { s.foglio = 1; s.frec = null; s.sel = s.nome = 'A4'; s.barra = 'Scaduto'; }).va('A4', .6, .9, .8).scrivi('Insoluto', (s, t) => { s.celle.Elenchi.A4 = {t, k: 'nota'}; s.barra = t; }, 5).frase(1).clic('foglio:Pagamenti', s => { s.foglio = 0; s.frec = s.sel = s.nome = 'B3'; s.barra = ''; }).clic('frec', s => { s.tendina = ['Pagato', 'In attesa', 'Insoluto']; }).frase(2, 0).cerchia('voce:Insoluto').aspetta(1).scattaQui(),
  ],
};

const lettori = {};
document.fonts.load('20px PatrickHand').catch(() => {}).then(() => { document.querySelectorAll('.anim').forEach(el => { lettori[el.dataset.scena] = new Matita.Lettore(el, scene[el.dataset.scena]); });
  // Se ci sono più voci registrate, si può scegliere quale ascoltare
  const tipi = typeof TEMPI === 'undefined' ? [] : Object.keys(TEMPI);
  if (tipi.length > 1) document.querySelectorAll('.anim .suoni').forEach(s => tipi.forEach(t => { const b = document.createElement('button'); b.type = 'button'; b.className = 'tipo'; b.dataset.tipo = t; b.textContent = {f: 'Femminile', m: 'Maschile'}[t] || t; b.setAttribute('aria-pressed', t === Matita.Suono.tipo); b.onclick = () => { Matita.Suono.tipo = t; for (const k in lettori) { const l = lettori[k], i = l.quale(), va = l.va; l.ferma(); l.monta(); l.t = l.visto ? l.cop.inizi[i] : 0; l.quadro(); if (va) l.parti(); } document.querySelectorAll('.tipo').forEach(x => x.setAttribute('aria-pressed', x.dataset.tipo === t)); }; s.append(b); }));
  Matita.Suono.prepara(); window.animazioniPronte = true; });
// Nella stampa l'animazione diventa una striscia di fotogrammi
window.fotogrammi = () => { for (const k in lettori) { const el = lettori[k].el, o = el.querySelector('.striscia'); if (o.children.length) continue; lettori[k].fotogrammi().forEach((src, i) => { const fg = document.createElement('figure'), im = new Image(), c = document.createElement('figcaption'); im.src = src; im.alt = ''; const li = lettori[k].li[i]; c.innerHTML = `<b>${i + 1}. ${li.querySelector('button').innerHTML}</b> ${li.querySelector('p').innerHTML}`; fg.append(im, c); o.append(fg); }); } };
addEventListener('beforeprint', window.fotogrammi);
}
