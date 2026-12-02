// Linha do Rap #1 — direção: fases da linha, câmera, avisos impressos, contador de ano.
// Os tempos vêm da narração (cenas.js, gerado de narracao_tempos.json): cada estação acende quando a voz fala dela.
import { clamp, lerp, seg, ss, eio, eo, ei, back, monotone } from '/core/lib.js';

const CEN = window.CENAS, NARR = window.NARR_DUR, HOLD_END = 10;   // 10 s de mapa inteiro no fim (tela final do YouTube)
const DUR = NARR + HOLD_END;
const G = 100, W = v => v * G;
const ST = window.NET.ST;
const EST = CEN.filter(c => c.ano);                     // as 12 estações, em ordem
const ini = id => CEN.find(c => c.id === id).ini;
const FIM = CEN.find(c => c.id === 'fim').ini;
const ACC = '#E3002B', LINEC = '#F2B705';

// ------------------------------------------------------------------ fases: a ponta da caneta chega à estação quando a voz começa a falar dela
const P = (a, b, t0, t1, year) => ({ path: '1', a, b, t0, t1, year });
const PHASES = [P(EST[0].id, EST[0].id, EST[0].ini + .15, EST[0].ini + .16, EST[0].ano)];
for (let i = 1; i < EST.length; i++) { const t1 = EST[i].ini + .35, t0 = Math.max(EST[i - 1].ini + 1, t1 - 1.6); PHASES.push(P(EST[i - 1].id, EST[i].id, t0, t1, EST[i].ano)); }

// ------------------------------------------------------------------ avisos impressos (canto superior esquerdo do bloco, em G)
const CALL = {
  s1980: [-19.2, -6.0], s1984: [-15.2, -6.0], s1985: [-11.2, -6.0], s1988: [-12.6, -2.6], s1990: [-4.2, 0.9], s1997: [-0.2, 0.9],
  s1999: [3.8, 0.9], s2018: [9.0, -3.6], s2019: [3.4, -9.4], s2023: [10.8, -6.0], s2024: [14.6, -9.9], s2026: [15.0, -1.7],
};
const callWin = i => [EST[i].ini + .55, i + 1 < EST.length ? EST[i + 1].ini + .25 : FIM + .3];

// ------------------------------------------------------------------ câmera
const lz = (a, b, u) => Math.exp(lerp(Math.log(a), Math.log(b), u));
function mixCam(a, b, u) { return { x: lerp(a.x, b.x, u), y: lerp(a.y, b.y, u), z: lz(a.z, b.z, u), tilt: lerp(a.tilt, b.tilt, u), head: lerp(a.head, b.head, u), ap: lerp(a.ap || 0, b.ap || 0, u), focus: 1 }; }
// alvo de cada estação: o meio entre a estação e o seu aviso, para os dois caberem no quadro
function alvo(i) {
  const id = EST[i].id, s = ST[id], c = CALL[id];
  const x = (s[0] + c[0] + 1.7) / 2, y = (s[1] + c[1] + .8) / 2;
  const sw = i % 2 ? 1 : -1;
  return { x: W(x), y: W(y) + 40, z: 1.4, tilt: 22, head: 4 * sw, ap: 9 };
}
const ABRE = { x: W(-17.6), y: W(-9.6), z: 1.75, tilt: 34, head: -10, ap: 18 };
const TODO = { x: W(1.6), y: W(-2.4), z: .37, tilt: 0, head: 0, ap: 0 };
function camera(t) {
  if (t < EST[0].ini - 1.4) {                   // abertura: o título impresso no mapa, câmera baixa que desliza
    const u = seg(t, 0, EST[0].ini - 1.4);
    return mixCam({ ...ABRE, x: ABRE.x - 160, tilt: 40 }, ABRE, eio(u));
  }
  if (t < EST[0].ini + .6) return mixCam(ABRE, alvo(0), eio(seg(t, EST[0].ini - 1.4, EST[0].ini + .6)));
  if (t >= FIM) {                                // recua até o mapa inteiro, visto de cima
    const a = camera(FIM - .001);
    return mixCam(a, TODO, eio(seg(t, FIM, FIM + 4.2)));
  }
  let i = 0; for (let k = 0; k < EST.length; k++) if (t >= EST[k].ini - .3) i = k;
  const cur = alvo(i);
  // respiração lenta durante a estação
  const k = t - EST[i].ini; cur.z *= 1 + .035 * ss(seg(k, .6, 9));
  if (i === 0) return cur;
  const prev = { ...alvo(i - 1) }; prev.z *= 1.035;
  const u = eio(seg(t, EST[i].ini - .3, EST[i].ini + 1.3));
  const mid = mixCam(prev, cur, u); mid.z *= 1 - .12 * Math.sin(Math.PI * u);   // abre um pouco no caminho
  return mid;
}

// ------------------------------------------------------------------ mobília: título no canto do mapa e bloco final
const SHEET = [W(-23.5), W(-12.6), W(26), W(7.4)];
function furniture(c, t, view, k) {
  const { F, INK, MUTED } = k;
  c.save(); c.textBaseline = 'alphabetic'; c.textAlign = 'left';
  c.fillStyle = INK; c.fillRect(W(-21.6), W(-11.75), 90, 10);
  c.font = F(900, 92); c.fillText('LINHA DO RAP', W(-21.6), W(-10.65));
  c.font = F(600, 36); c.fillText('Rap nacional · 1980 → 2026', W(-21.6), W(-10.1));
  c.font = F(500, 24); c.fillStyle = MUTED; c.fillText('Mapa ilustrativo · RapVoz', W(-21.6), W(-9.68));
  // bloco final, no canto de baixo à direita da folha
  const a = seg(t, FIM + 2.6, FIM + 3.4);
  if (a > 0) {
    c.globalAlpha = a; c.fillStyle = ACC; c.fillRect(W(10.4), W(.7), 90, 10);
    c.fillStyle = INK; c.font = F(900, 130); c.fillText('A linha continua.', W(10.4), W(2.0));
    c.font = F(600, 50); c.fillStyle = '#3d3a34'; c.fillText('12 estações · 46 anos de rap nacional', W(10.4), W(2.65));
    c.font = F(800, 46); c.fillStyle = INK; c.fillText('RAPVOZ', W(10.4), W(3.25));
  }
  c.restore();
}

// ------------------------------------------------------------------ aviso impresso de cada estação
function aviso(c, t, i, k) {
  const { F, INK } = k; const [a0, a1] = callWin(i); if (t < a0 || t > a1 + .4) return;
  const e = EST[i], [gx, gy] = CALL[e.id], x = W(gx), y = W(gy);
  const u = seg(t, a0, a0 + .5), out = 1 - seg(t, a1, a1 + .4);
  c.save(); c.globalAlpha = out;
  c.font = F(900, 58); const wy = c.measureText(String(e.ano)).width;
  c.font = F(800, 34); const wn = c.measureText(e.nome).width;
  c.font = F(600, 24); const wt = c.measureText(e.nota).width;
  const bw = Math.max(wy, wn, wt) + 70, bh = 168;
  // bloco de papel com sombra leve (sem borda), que se abre a partir da barra
  c.save(); c.beginPath(); c.rect(x - 20, y - 20, (bw + 40) * eo(u) + 20, bh + 60); c.clip();
  c.fillStyle = 'rgba(244,240,231,.97)'; c.shadowColor = 'rgba(0,0,0,.16)'; c.shadowBlur = 16; c.shadowOffsetY = 5;
  c.beginPath(); c.roundRect(x - 14, y - 6, bw + 14, bh, 8); c.fill(); c.shadowColor = 'transparent';
  c.fillStyle = ACC; c.fillRect(x, y + 10, 10, bh - 32);
  c.textAlign = 'left'; c.textBaseline = 'alphabetic';
  c.fillStyle = INK; c.font = F(900, 58); c.fillText(String(e.ano), x + 30, y + 58);
  c.font = F(800, 34); c.fillText(e.nome, x + 30, y + 104);
  c.font = F(600, 24); c.fillStyle = '#4a4740'; c.fillText(e.nota, x + 30, y + 140);
  c.restore();
  // ponto "você está aqui" pulsando sobre a estação
  const s = ST[e.id], px = W(s[0]), py = W(s[1]), kk = t - a0;
  c.globalAlpha = out * seg(t, a0, a0 + .3);
  for (const ph of [0, .6]) { const q = ((kk + ph) % 1.2) / 1.2; c.strokeStyle = `rgba(227,0,43,${.5 * (1 - q)})`; c.lineWidth = 3; c.beginPath(); c.arc(px, py, 17 + 30 * q, 0, 7); c.stroke(); }
  c.fillStyle = '#fff'; c.beginPath(); c.arc(px, py, 21, 0, 7); c.fill(); c.fillStyle = ACC; c.beginPath(); c.arc(px, py, 17, 0, 7); c.fill();
  c.restore();
}
function annotations(c, t, view, k) { for (let i = 0; i < EST.length; i++) aviso(c, t, i, k); }

// ------------------------------------------------------------------ contador de ano (placa esmaltada, canto superior esquerdo da tela)
function digitsAt(v, n) { const out = []; for (let i = n - 1; i >= 0; i--) { const p = Math.pow(10, i); const d = Math.floor(v / p) % 10; const rest = v % p; const roll = p === 1 ? v % 1 : (rest > p - 1 ? rest - (p - 1) : 0); out.push(d + (p === 1 ? v % 1 : roll)); } return out; }
function drum(c, x, y, w, h, pos, F) {
  c.save(); c.beginPath(); c.roundRect(x, y, w, h, 5); c.clip();
  const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, '#9c968a'); g.addColorStop(.18, '#efe9dc'); g.addColorStop(.5, '#faf6ee'); g.addColorStop(.82, '#efe9dc'); g.addColorStop(1, '#9c968a');
  c.fillStyle = g; c.fillRect(x, y, w, h);
  const d = Math.floor(pos) % 10, f = pos - Math.floor(pos);
  c.font = F(800, h * .7); c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = '#1b1c1e';
  for (const dd of [-1, 0, 1, 2]) c.fillText(String((d + dd + 10) % 10), x + w / 2, y + h / 2 + (dd - f) * h + 2);
  const sh = c.createLinearGradient(0, y, 0, y + h); sh.addColorStop(0, 'rgba(0,0,0,.35)'); sh.addColorStop(.25, 'rgba(0,0,0,0)'); sh.addColorStop(.75, 'rgba(0,0,0,0)'); sh.addColorStop(1, 'rgba(0,0,0,.35)'); c.fillStyle = sh; c.fillRect(x, y, w, h);
  c.restore();
}
const YK = [[0, EST[0].ano]]; EST.forEach((e, i) => { if (i) YK.push([e.ini - .25, EST[i - 1].ano]); YK.push([e.ini + .7, e.ano]); });
const yearTrack = monotone(YK);
function odometer(c, t, F) {
  const vis = seg(t, EST[0].ini - .2, EST[0].ini + .3) * (1 - seg(t, FIM + 1.5, FIM + 2.2)); if (vis <= 0) return;
  c.save(); c.globalAlpha = vis; const w = 330, h = 104, x = 1920 - 64 - w, y = 56;
  c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 18; c.shadowOffsetY = 6;
  c.fillStyle = '#1f2023'; c.beginPath(); c.roundRect(x, y, w, h, 14); c.fill(); c.shadowColor = 'transparent';
  for (const [sx, sy] of [[x + 12, y + 12], [x + w - 12, y + 12], [x + 12, y + h - 12], [x + w - 12, y + h - 12]]) { c.fillStyle = '#6c6e72'; c.beginPath(); c.arc(sx, sy, 4, 0, 7); c.fill(); }
  c.fillStyle = '#efe8d8'; c.font = F(800, 26); c.textAlign = 'left'; c.textBaseline = 'alphabetic'; c.fillText('ANO', x + 30, y + 62);
  const yr = yearTrack(t), ds = digitsAt(yr, 4);
  ds.forEach((p, i) => drum(c, x + 118 + i * 46, y + 22, 40, 60, p, F));
  c.restore();
}
function overlay(c, t, O) { odometer(c, t, O.F); }

// ------------------------------------------------------------------ rótulos: o nome impresso aparece depois que o aviso da estação sai
const labelOnly = t => EST.filter((e, i) => t > callWin(i)[1] + .1 || t >= FIM).map(e => e.id);

export const DATA = {
  DUR, SHEET, PHASES, camera, furniture, annotations, overlay, labelOnly,
  noRoundel: [], roundelPos: { '1': [-19.6, -7] },
  roundelAlpha: () => 1, hubLabelScale: z => clamp(Math.pow(.85 / z, .9), 1, 2.6),
  LABEL_PREF: { s1980: 'n', s1984: 's', s1985: 'n', s1988: 'w', s1990: 's', s1997: 'n', s1999: 's', s2018: 'e', s2019: 'w', s2023: 's', s2024: 'n', s2026: 'e' },
  cues: [], init() {},
};
