// Linha do Rap #1 — o rap nacional como uma linha de metrô (desenho nosso, octilinear). G = 100 unidades.
// Estações: [x, y, nome, nota, tier]. x cresce para leste, y para o sul.
(function () {
const G = 100;
const ST = {
  s1980: [-18, -7, 'Melô do Tagarela', 'RCA · 1980', 1],
  s1984: [-14, -7, 'Rua 24 de Maio', 'Centro de SP', 1],
  s1985: [-10, -7, 'São Bento', 'Estação do metrô', 1],
  s1988: [-7, -3, 'Cultura de Rua', 'Primeiro LP de rap', 1],
  s1990: [-3, 0, 'Holocausto Urbano', "Racionais MC's", 1],
  s1997: [1, 0, 'Sobrevivendo no Inferno', '+1,5 milhão de cópias', 1],
  s1999: [5, 0, 'Casa do Hip Hop', 'Diadema', 1],
  s2018: [8, -3, 'Unicamp', 'Leitura obrigatória', 1],
  s2019: [8, -7, 'AmarElo', 'Emicida', 1],
  s2023: [12, -7, 'Decreto 11.784', 'Os 5 elementos', 1],
  s2024: [16, -7, 'Patrimônio de SP', 'Lei 17.896', 1],
  s2026: [19, -3, 'Câmara e Escola', 'Hip-hop nacional', 1],
};
const LINES = [
  { id: '1', bullet: 'RAP', ink: true, color: '#F2B705', route: ['s1980', 's1984', 's1985', 's1988', 's1990', 's1997', 's1999', 's2018', 's2019', 's2023', 's2024', 's2026'] },
];
function pt(it) {
  if (typeof it === 'string') { const s = ST[it]; if (!s) throw new Error('no station ' + it); return [s[0], s[1]]; }
  if (typeof it[0] === 'string') { const s = ST[it[0]]; return [s[0] + it[1], s[1] + it[2]]; }
  return [it[0], it[1]];
}
const sid = it => typeof it === 'string' ? it : (typeof it[0] === 'string' ? it[0] : null);
function expand(route) {
  const out = [], ids = []; let diagFirst = false;
  for (const it of route) {
    if (it === '/') { diagFirst = true; continue; }
    const p = pt(it);
    if (out.length) {
      const a = out[out.length - 1], dx = p[0] - a[0], dy = p[1] - a[1], ax = Math.abs(dx), ay = Math.abs(dy);
      if (ax > 1e-6 && ay > 1e-6 && Math.abs(ax - ay) > 1e-6) {
        const d = Math.min(ax, ay), sx = Math.sign(dx), sy = Math.sign(dy);
        const bend = diagFirst ? [a[0] + sx * d, a[1] + sy * d] : [p[0] - sx * d, p[1] - sy * d];
        out.push(bend); ids.push(null);
      }
    }
    out.push(p); ids.push(sid(it)); diagFirst = false;
  }
  return { pts: out, ids };
}
// um rio decorativo, sem nome, cruzando o mapa (a linha passa por cima numa ponte: não é túnel)
const WATER = [{ id: 'rio', line: [[-32, 3.6], [-12, 3.6], [-9, 5.6], [10, 5.6], [13, 3.6], [32, 3.6]], outer: 0.7, inner: 0.64 }];
window.NET = { G, ST, LINES, WATER, LINKS: [], pt, sid, expand };
})();
