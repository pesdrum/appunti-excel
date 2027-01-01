// Matite colorate: il motore delle animazioni. Disegna su canvas, niente video.
// Una scena è una lista di passi; ogni passo è una lista di azioni (vedi scene.js).
// Lo stato a un istante t si ricalcola da capo, quindi si può saltare a qualsiasi passo.
const Matita = (() => {
const C = {nero:'#37373f', grigio:'#8b9099', chiaro:'#c3c8cf', verde:'#3f8f5b', blu:'#2f6ea8', cielo:'#8fc1e6', arancio:'#ee7f2d', pesca:'#f7bd94', rosso:'#d1493f', giallo:'#f6cf4a', legno:'#e9c79a', rosa:'#ee9aa0', carta:'#fdfbf5'};
const FONT = 'PatrickHand,"Comic Sans MS",cursive';
const grana = {};
function caso(seme) { let a = seme | 0; return () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function seme(...n) { let h = 2166136261; for (const x of n) h = Math.imul(h ^ Math.round(x * 7), 16777619); return h ^ h >>> 13; }
// Un pastello: il colore con i puntini di carta che restano scoperti
function pastello(g, col) {
  if (!grana[col]) {
    const n = 192, c = document.createElement('canvas'); c.width = c.height = n;
    const k = c.getContext('2d'); k.fillStyle = col; k.fillRect(0, 0, n, n);
    const d = k.getImageData(0, 0, n, n), r = caso(77), b = Array.from({length: n * n}, r);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const q = (i, j) => b[(y + j + n) % n * n + (x + i + n) % n], v = (q(0,0) * 2 + q(1,0) + q(0,1) + q(1,1) + q(-1,0)) / 6;
      d.data[(y * n + x) * 4 + 3] = Math.max(25, Math.min(255, (v - .22) * 620));
    }
    k.putImageData(d, 0, 0); grana[col] = c;
  }
  return g.createPattern(grana[col], 'repeat');
}

class Foglio {
  constructor(g) { this.g = g; this.pos = {}; this.inizia(Infinity, 0); this.pat = {}; }
  inizia(limite, v) { this.lim = limite; this.usato = 0; this.v = v; this.punta = null; }
  col(c) { c = C[c] || c; return this.pat[c] ||= pastello(this.g, c); }
  // quanto di questo segno è già stato disegnato (serve quando la matita traccia la scena)
  quota(costo) { const f = Math.max(0, Math.min(1, (this.lim - this.usato) / costo)); this.usato += costo; return f; }
  linea(x1, y1, x2, y2, o = {}) {
    const len = Math.hypot(x2 - x1, y2 - y1), q = this.quota(20 + len * .5); if (!q) return;
    const {g} = this, n = Math.max(2, Math.round(len / 46)), r = caso(seme(x1, y1, x2, y2, this.v)), j = o.j ?? 1.25;
    x2 = x1 + (x2 - x1) * q; y2 = y1 + (y2 - y1) * q;
    g.strokeStyle = this.col(o.c || 'nero'); g.lineWidth = o.w || 2; g.lineCap = g.lineJoin = 'round';
    for (let k = 0; k < (o.uno ? 1 : 2); k++) {
      g.globalAlpha = k ? .55 : 1; g.beginPath(); let px = x1 + (r() - .5) * j * 2, py = y1 + (r() - .5) * j * 2; g.moveTo(px, py);
      for (let i = 1; i <= n; i++) { const a = i / n, x = x1 + (x2 - x1) * a + (r() - .5) * j * 1.8, y = y1 + (y2 - y1) * a + (r() - .5) * j * 1.8; g.quadraticCurveTo(px + (x - px) * .5 + (r() - .5) * j, py + (y - py) * .5 + (r() - .5) * j, x, y); px = x; py = y; }
      g.stroke();
    }
    g.globalAlpha = 1; this.punta = [x2, y2];
  }
  riq(x, y, w, h, o) { this.linea(x - 1, y, x + w + 1, y, o); this.linea(x + w, y - 1, x + w, y + h + 1, o); this.linea(x + w + 1, y + h, x - 1, y + h, o); this.linea(x, y + h + 1, x, y - 1, o); }
  // tratteggio fitto: lo spazio colorato a matita
  tratti(x, y, w, h, c, o = {}) {
    const {g} = this, sp = o.sp || 5.5, q = this.quota(30 + w * h / 90); if (!q) return;
    const r = caso(seme(x, y, w, h, this.v)), inc = Math.min(h * .6, 46), tot = w + inc, al = o.a ?? .8; let ux = x, uy = y;
    g.save(); g.beginPath(); g.rect(x - 1, y - 1, w + 2, h + 2); g.clip(); g.strokeStyle = this.col(c); g.lineCap = 'round';
    // prima un velo leggero, poi i tratti della matita, a gruppi di pressione diversa
    g.globalAlpha = al * .42; g.fillStyle = this.col(c); g.fillRect(x, y, w * q, h);
    for (let giro = 0; giro < 3; giro++) { g.beginPath();
      for (let a = -2 + giro * sp; a < tot * q; a += sp * 3) { const k = a + (r() - .5) * 3, su = r() * 5 - 2, gi = r() * 7 - 2; ux = x + k; uy = y + su; g.moveTo(ux, uy); g.quadraticCurveTo(x + k - inc * .5 + (r() - .5) * 4, y + h / 2, x + k - inc, y + h - gi); }
      g.lineWidth = (o.w || sp) * [.95, .6, .78][giro]; g.globalAlpha = Math.min(1, al * [1, .75, 1.15][giro]); g.stroke(); }
    g.restore();
    this.punta = [Math.min(x + w, ux), uy];
  }
  // colore pieno, per mettere testo chiaro sopra
  pieno(x, y, w, h, c) { const q = Math.min(1, Math.max(0, (this.lim - this.usato) / (30 + w * h / 90))); if (q) { this.g.globalAlpha = .7; this.g.fillStyle = C[c] || c; this.g.fillRect(x, y, w * q, h); this.g.globalAlpha = 1; } this.tratti(x, y, w, h, c, {a: .9}); }
  bianco(x, y, w, h) { if (this.lim <= this.usato) return; this.g.fillStyle = C.carta; this.g.fillRect(x, y, w, h); }
  testo(s, x, y, o = {}) {
    const {g} = this; s = String(s); g.font = `${o.s || 21}px ${FONT}`; const w = g.measureText(s).width, q = this.quota(8 + s.length * 5); if (!q) return w;
    g.fillStyle = C[o.c] || o.c || C.nero; g.textBaseline = 'middle'; g.textAlign = 'left';
    const x0 = o.al === 'c' ? x - w / 2 : o.al === 'd' ? x - w : x, t = q < 1 ? s.slice(0, Math.ceil(s.length * q)) : s;
    g.fillText(t, x0, y); if (o.b) g.fillText(t, x0 + .8, y + .3);
    this.punta = [x0 + w * q, y]; return w;
  }
  largo(s, k = 21) { this.g.font = `${k}px ${FONT}`; return this.g.measureText(s).width; }
  giro(x, y, w, h, q = 1, c = 'arancio', k = 4) { // cerchio a mano attorno a un punto importante
    const {g} = this, r = caso(seme(x, y, w, h, this.v)), rx = w / 2 + 9, ry = h / 2 + 7, n = 30, fine = Math.ceil(n * 1.12 * q);
    g.strokeStyle = this.col(c); g.lineWidth = k; g.lineCap = 'round'; g.beginPath(); let p;
    for (let i = 0; i <= fine; i++) { const a = .18 + i / n * 6.283, d = 1 + i / n * .06; p = [x + w / 2 + Math.cos(a) * rx * d + (r() - .5) * 1.6, y + h / 2 + Math.sin(a) * ry * d + (r() - .5) * 1.6]; i ? g.lineTo(...p) : g.moveTo(...p); }
    g.stroke(); return p;
  }
  poli(pts, c, contorno = true) { const {g} = this; if (c) { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.closePath(); g.fillStyle = C.carta; g.fill(); g.fillStyle = C[c] || c; g.globalAlpha = .72; g.fill(); g.globalAlpha = 1; g.fillStyle = this.col(c); g.fill(); } if (contorno) pts.forEach((p, i) => this.linea(...p, ...pts[(i + 1) % pts.length], {w: 1.8, j: .6, uno: 1})); }
  matita(x, y, k, scatto) {
    const {g} = this, l = this.lim; this.lim = Infinity; g.save(); g.translate(x, y); g.scale(k, k); g.rotate(.86 + Math.sin(this.v * 2) * .02);
    this.poli([[0,0],[26,-10],[26,10]], 'legno'); this.poli([[0,0],[9,-3.4],[9,3.4]], 'nero', false);
    this.poli([[26,-10],[112,-10],[112,10],[26,10]], 'arancio'); this.linea(27, -3, 111, -3, {w: 1.3, uno: 1, c: '#b9560f'}); this.linea(27, 4, 111, 4, {w: 1.3, uno: 1, c: '#b9560f'});
    this.poli([[112,-10],[121,-10],[121,10],[112,10]], 'chiaro'); this.poli([[121,-9],[136,-8],[138,0],[136,8],[121,9]], 'rosa'); g.restore();
    if (scatto > 0 && scatto < 1) for (let i = 0; i < 7; i++) { const a = 1.9 + i * .68, d = (9 + scatto * 13) * k; this.linea(x + Math.cos(a) * d, y + Math.sin(a) * d, x + Math.cos(a) * (d + 11 * k), y + Math.sin(a) * (d + 11 * k), {c: 'rosso', w: 3.2, uno: 1, j: .4}); }
    this.lim = l;
  }
}

const ATTACCO = .35; // la voce parte poco dopo l'inizio del passo
const dolce = p => p < .5 ? 2 * p * p : 1 - (2 - 2 * p) ** 2 / 2, tra = (a, b, p) => a + (b - a) * p;
const copia = o => JSON.parse(JSON.stringify(o));

// Il copione: le azioni che una scena può usare. I bersagli sono i nomi registrati dal disegno in foglio.pos
class Copione {
  constructor(scena, foglio, passi, voce) { this.scena = scena; this.f = foglio; this.az = []; this.t = 0; this.s = copia(scena.base); this.inizi = []; this.foto = []; scena.passi.forEach((fn, i) => { const t0 = this.t; this.inizi.push(t0); this.v = voce && voce[i]; this.scatto = null; this.agg(0, s => { s.anelli = []; }); fn(this); this.gesti = (this.gesti || []).concat(this.t - t0); this.aspetta(this.v ? Math.max(.8, ATTACCO + this.v.d + .9 - (this.t - t0)) : Math.max(1.3, 2 + (passi[i] || 0) * .052 - (this.t - t0))); this.foto.push(this.scatto ?? this.t - .05); }); }
  agg(d, fn) { this.az.push({t: this.t, d, fn}); fn(this.s, 1); this.t += d; return this; }
  dove(b) { if (Array.isArray(b)) return b; this.f.pos = {}; this.f.inizia(Infinity, 0); this.scena.disegna(this.f, this.s); const p = this.f.pos[b]; if (!p) throw Error('Bersaglio assente: ' + b); return p; }
  fa(fn, d = 0) { return this.agg(d, fn); }
  aspetta(d) { return this.agg(d, () => {}); }
  // aspetta che la voce cominci la frase n (da 0) di questo passo; anticipo: secondi prima
  frase(n, anticipo = .2) { const d = this.v ? this.inizi.at(-1) + ATTACCO + this.v.f[n] - anticipo - this.t : 0; return d > 0 ? this.aspetta(d) : this; }
  cam(largo, stretto, d = .9) { const da = copia(this.s.cam); return this.agg(d, (s, p) => { p = dolce(p); s.cam = {l: largo.map((v, i) => tra(da.l[i], v, p)), s: (stretto || largo).map((v, i) => tra(da.s[i], v, p))}; }); }
  va(b, d = .75, ax = .5, ay = .6) { const q = this.dove(b), x = q[0] + q[2] * ax, y = q[1] + q[3] * ay, [x0, y0] = this.s.penna; return this.agg(d, (s, p) => { const e = dolce(p); s.penna = [tra(x0, x, e), tra(y0, y, e) - Math.sin(Math.PI * e) * Math.min(26, Math.abs(x - x0) * .12)]; }); }
  clic(b, fn, d, ax, ay) { this.va(b, d, ax, ay); this.agg(.32, (s, p) => { s.scatto = p; }); this.agg(0, s => { s.scatto = 0; }); return fn ? this.agg(.25, fn) : this; }
  cerchia(b, d = .7) { const q = this.dove(b); this.va([q[0] + q[2] + 9, q[1] + q[3] * .6, 0, 0], .5); return this.agg(d, (s, p) => { const k = s.anelli.length; s.anelli.push({q, p}); s.penna = [q[0] + q[2] / 2 + Math.cos(.18 + 7 * p) * (q[2] / 2 + 9), q[1] + q[3] / 2 + Math.sin(.18 + 7 * p) * (q[3] / 2 + 7)]; }); }
  togli() { return this.agg(0, s => { s.anelli = []; }); }
  scrivi(txt, metti, v = 15) { return this.agg(txt.length / v, (s, p) => metti(s, txt.slice(0, Math.round(txt.length * p)), p < 1)).aspetta(.25); }
  disegna(d = 2.4) { return this.agg(d, (s, p) => { s.traccia = p; }); }
  scattaQui() { this.scatto = this.t; return this; }
}

// Un solo altoparlante per la pagina: voce e musica. Riusare gli stessi due elementi serve a iPhone e iPad.
const Suono = {
  tipo: typeof TEMPI === 'undefined' ? '' : Object.keys(TEMPI)[0], voce: new Audio(), musica: new Audio(), file: '', attivo: {voce: true, musica: true},
  prepara() { try { Object.assign(this.attivo, JSON.parse(localStorage.getItem('appunti-audio') || '{}')); } catch {} this.musica.preload = this.voce.preload = 'none'; this.musica.loop = true; this.musica.src = 'audio/sottofondo.mp3'; this.applica(); },
  applica() { this.voce.muted = !this.attivo.voce; this.musica.muted = !this.attivo.musica; document.querySelectorAll('.anim [data-suono]').forEach(b => b.setAttribute('aria-pressed', this.attivo[b.dataset.suono])); },
  cambia(q) { this.attivo[q] = !this.attivo[q]; this.applica(); try { localStorage.setItem('appunti-audio', JSON.stringify(this.attivo)); } catch {} },
  suona(a) { const p = a.play(); if (p) p.catch(() => {}); },
  // I brani si tengono in memoria: così si può ripartire da qualsiasi punto anche se il server non lo consente
  pronti: {},
  carica(f) { if (f in this.pronti) return; this.pronti[f] = ''; fetch(f).then(r => r.ok ? r.blob() : Promise.reject()).then(b => { this.pronti[f] = URL.createObjectURL(b); }).catch(() => { this.pronti[f] = f; }); },
  zitto() { this.voce.pause(); this.musica.pause(); },
};

class Lettore {
  constructor(el, scena) {
    this.el = el; this.nome = el.dataset.scena; this.cv = el.querySelector('canvas'); this.li = [...el.querySelectorAll('.copione li')]; this.g = this.cv.getContext('2d'); this.f = new Foglio(this.g); this.scena = scena;
    this.monta(); this.t = 0; this.va = false; this.visto = false;
    const q = s => el.querySelector(s); this.bp = q('.vai'); this.dida = q('.dida'); this.barra = q('.avanz'); this.copertina = q('.copertina');
    this.bp.onclick = this.copertina.onclick = () => this.va ? this.ferma() : this.parti();
    q('.prec').onclick = () => this.passo(this.quale() - (this.t - this.cop.inizi[this.quale()] > 1.5 ? 0 : 1)); q('.succ').onclick = () => this.passo(this.quale() + 1);
    this.li.forEach((l, i) => l.querySelector('button').onclick = () => this.passo(i));
    el.querySelectorAll('[data-suono]').forEach(b => b.onclick = () => Suono.cambia(b.dataset.suono));
    this.barra.oninput = () => { this.visto = true; this.t = this.barra.value / 1000 * this.fine; this.salta = true; this.quadro(); };
    new ResizeObserver(() => this.misura()).observe(this.cv); new IntersectionObserver(v => { if (!v[0].isIntersecting) this.ferma(); }).observe(this.cv);
    document.addEventListener('visibilitychange', () => { if (document.hidden) this.ferma(); });
    this.quadrante = q('.quadro'); this.bi = q('.intero'); this.bi.onclick = () => this.intero(!this.quadrante.classList.contains('pieno'));
    document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) this.intero(false); });
    document.addEventListener('keydown', e => { if (!this.quadrante.classList.contains('pieno')) return; const k = e.key; if (k === 'Escape') this.intero(false); else if (k === 'ArrowRight' && e.target !== this.barra) q('.succ').click(); else if (k === 'ArrowLeft' && e.target !== this.barra) q('.prec').click(); else if (k === ' ') { e.preventDefault(); this.bp.click(); } });
    this.barra.value = 0; this.misura();
  }
  // Prepara tempi e copione per la voce scelta
  monta() {
    const voce = this.tempi = typeof TEMPI === 'undefined' ? null : TEMPI[Suono.tipo][this.nome];
    if (voce && voce.length !== this.li.length) throw Error('Voce e passi non coincidono: ' + this.nome);
    this.cop = new Copione(this.scena, this.f, this.li.map(l => l.textContent.length), voce); this.fine = this.cop.t;
  }
  // Schermo intero. Dove il browser non lo consente (iPhone) il riquadro riempie comunque la finestra.
  intero(si) {
    if (si === this.quadrante.classList.contains('pieno')) return;
    this.quadrante.classList.toggle('pieno', si); document.body.classList.toggle('fermo', si); this.bi.textContent = si ? 'Esci' : 'Schermo intero';
    if (si) this.bp.focus({preventScroll: true});
    if (si) this.quadrante.requestFullscreen?.().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
    if (!si) this.el.scrollIntoView({block: 'nearest'});
  }
  // Tiene insieme voce e disegno: mentre la voce parla, è lei a dare il tempo. Restituisce false se deve ancora caricarsi.
  audio() {
    if (!this.tempi) return true;
    const i = this.quale(), v = Suono.voce, file = `audio/${Suono.tipo}/${this.nome}-${i + 1}.mp3`, q = this.t - this.cop.inizi[i] - ATTACCO;
    Suono.carica(file); if (this.tempi[i + 1]) Suono.carica(`audio/${Suono.tipo}/${this.nome}-${i + 2}.mp3`);
    const src = Suono.pronti[file] || file;
    if (Suono.file !== file || (this.salta && Suono.src !== src)) { v.pause(); v.src = src; Suono.file = file; Suono.src = src; this.salta = true; this.attesa = 0; }
    if (q < 0 || q >= this.tempi[i].d) { if (q < 0 && v.readyState < 2 && !this.attesa) { v.preload = 'auto'; v.load(); this.attesa = 1; } if (!v.paused && q < 0) v.pause(); return true; }
    if (v.error) return true;
    const aspetta = () => performance.now() - (this.fermo ||= performance.now()) > 4000;
    if (this.salta && q > .3 && !Suono.pronti[file]) return aspetta();
    if (this.salta && v.readyState >= 1) { if (Math.abs(v.currentTime - q) > .08) v.currentTime = q; this.salta = false; }
    if (v.paused && !v.ended) Suono.suona(v);
    if (v.readyState < 3 || this.salta) return aspetta();
    this.fermo = 0; const d = v.currentTime - q; if (!v.paused && Math.abs(d) > .15 && Math.abs(d) < 1.5) this.t += d; else if (Math.abs(d) >= 1.5) this.salta = true;
    return true;
  }
  quale() { let i = 0; this.cop.inizi.forEach((t, k) => { if (this.t >= t - 1e-6) i = k; }); return i; }
  passo(i) { this.t = this.cop.inizi[Math.max(0, Math.min(this.li.length - 1, i))]; this.parti(); }
  parti() { if (this.t >= this.fine - .01) this.t = 0; this.visto = true; this.salta = true; this.fermo = 0; if (Lettore.ora && Lettore.ora !== this) Lettore.ora.ferma(); Lettore.ora = this; Suono.suona(Suono.musica); this.audio(); if (Suono.voce.paused) Suono.suona(Suono.voce); if (!this.va) { this.va = true; this.ora = performance.now(); this.ult = 0; requestAnimationFrame(n => this.giro(n)); } this.segna(); }
  ferma() { if (!this.va) return; this.va = false; Suono.zitto(); this.segna(); }
  giro(n) { if (!this.va) return; if (n - this.ult > 40) { if (this.audio()) this.t = Math.min(this.fine, this.t + Math.min(.2, Math.max(0, n - this.ora) / 1000)); this.ora = this.ult = n; this.quadro(); if (this.t >= this.fine) return this.ferma(); } requestAnimationFrame(k => this.giro(k)); }
  segna() {
    const i = this.quale(), fin = this.t >= this.fine - .01; this.bp.textContent = this.va ? 'Pausa' : fin ? 'Rivedi' : 'Avvia'; this.copertina.hidden = this.visto;
    if (i !== this.ip || this.visto !== this.iv) { this.ip = i; this.iv = this.visto; this.li.forEach((l, k) => { const q = this.visto && k === i; l.classList.toggle('ora', q); q ? l.setAttribute('aria-current', 'step') : l.removeAttribute('aria-current'); }); const b = document.createElement('b'), d = document.createElement('span'); b.textContent = this.li[i].querySelector('button').textContent; d.textContent = this.li[i].querySelector('p').textContent; this.dida.replaceChildren(b, d); }
    this.barra.value = this.t / this.fine * 1000;
  }
  misura() { const w = this.cv.clientWidth, h = this.cv.clientHeight; if (!w) return; const k = Math.min(2, devicePixelRatio || 1, Math.max(1, 2560 / w)); this.cv.width = w * k; this.cv.height = h * k; this.f.pat = {}; this.quadro(); }
  quadro() { this.segna(); this.disegna(this.visto ? this.t : this.cop.foto[0]); }
  stato(t) { const s = copia(this.scena.base); for (const a of this.cop.az) { if (a.t > t) break; a.fn(s, a.d ? Math.min(1, (t - a.t) / a.d) : 1); } return s; }
  disegna(t, W = this.cv.width, H = this.cv.height) {
    const {g, f} = this, s = this.stato(t), r = s.cam[W / H < 1.25 ? 's' : 'l'], k = Math.min(W / r[2], H / r[3]), v = Math.floor(t * 5) % 3;
    g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = C.carta; g.fillRect(0, 0, W, H); g.globalAlpha = .07; g.fillStyle = pastello(g, '#8a7a55'); g.fillRect(0, 0, W, H); g.globalAlpha = 1;
    g.setTransform(k, 0, 0, k, W / 2 - (r[0] + r[2] / 2) * k, H / 2 - (r[1] + r[3] / 2) * k);
    if (s.traccia < 1) { f.inizia(Infinity, v); g.save(); g.beginPath(); g.rect(0, 0, 0, 0); g.clip(); this.scena.disegna(f, s); g.restore(); const tot = f.usato; f.inizia(tot * s.traccia, v); this.scena.disegna(f, s); if (f.punta) s.penna = f.punta; f.lim = Infinity; }
    else { f.inizia(Infinity, v); this.scena.disegna(f, s); }
    for (const a of s.anelli) f.giro(...a.q, a.p);
    if (!s.via) f.matita(...s.penna, Math.min(1.05, 1.25 / Math.sqrt(Math.max(1, k * 960 / W))), s.scatto);
  }
  // per il PDF: un fotogramma per passo
  fotogrammi() { const {width: w, height: h} = this.cv; this.cv.width = 1000; this.cv.height = 625; this.f.pat = {}; const r = this.cop.foto.map(t => { this.disegna(t); return this.cv.toDataURL('image/jpeg', .82); }); this.cv.width = w; this.cv.height = h; this.f.pat = {}; if (w) this.quadro(); return r; }
}
return {C, Foglio, Lettore, Suono};
})();
