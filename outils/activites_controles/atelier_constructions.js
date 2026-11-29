// Moteur : le texte de activites/atelier.js compris entre //<engine> et //</engine>, suivi de module.exports={evalAll,inter,runCheck,CH,perturbed,mulberry,agrandie,ampli}.
const E = require(process.env.MOTEUR || '/tmp/eng.js'); const CH = Object.fromEntries(E.CH.map(c => [c.id, c]));
function fig(objs0) { const o = JSON.parse(JSON.stringify(objs0)); let nid = o.reduce((m, x) => Math.max(m, x.id), 0) + 1;
  const add = x => { x.id = nid++; o.push(x); return x.id; };
  const B = { o, pt: (x, y) => add({ t: 'pt', k: 'free', x, y }), seg: (a, b) => add({ t: 'ln', k: 'seg', a, b }), line: (a, b) => add({ t: 'ln', k: 'line', a, b }),
    perp: (p, l) => add({ t: 'ln', k: 'perp', p, l }), par: (p, l) => add({ t: 'ln', k: 'par', p, l }), ci: (c, p) => add({ t: 'ci', c, p }), mid: (a, b) => add({ t: 'pt', k: 'mid', a, b }),
    on: (h, u) => add({ t: 'pt', k: 'on', o: h, u }),
    int: (o1, o2, i) => { const x = { t: 'pt', k: 'int', o1, o2, i }; const G = E.evalAll(o), P = E.inter(G.get(o1), G.get(o2)), r = P[1 - i];
      if (!P[i]) throw new Error('intersection absente'); if (r) { const q = o.find(z => z.t === 'pt' && G.get(z.id).ok && Math.hypot(G.get(z.id).x - r.x, G.get(z.id).y - r.y) < 1e-6 * (1 + Math.hypot(r.x, r.y))); if (q) x.autre = q.id; } return add(x); },
    // intersection autre que le point q (ce que fait l'élève en cliquant le bon croisement)
    intPas: (o1, o2, q) => { const G = E.evalAll(o), P = E.inter(G.get(o1), G.get(o2)), Q = G.get(q); const i = Math.hypot(P[0].x - Q.x, P[0].y - Q.y) > Math.hypot(P[1].x - Q.x, P[1].y - Q.y) ? 0 : 1; return B.int(o1, o2, i); } };
  return B; }
const init = (id, k) => { const o = CH[id].init(); o.forEach(x => { if (x.t === 'pt') { x.x *= k; x.y *= k; } }); return o; };
// Constructions justes. s = taille (figures libres), k = échelle de la figure donnée.
const C = {
  equi: (k, s) => { const F = fig([]), A = F.pt(-s / 2, 30), Bp = F.pt(s / 2, 40); F.int(F.ci(A, Bp), F.ci(Bp, A), 0); return F.o; },
  carre: (k, s) => { const F = fig([]), A = F.pt(-s / 2, 30), Bp = F.pt(s / 2, 45), l = F.line(A, Bp), pA = F.perp(A, l), D = F.int(pA, F.ci(A, Bp), 0), pB = F.perp(Bp, l); F.int(pB, F.par(D, l), 0); return F.o; },
  para: (k, s) => { const F = fig([]), A = F.pt(-s / 2, 30), Bp = F.pt(s / 2, 45), Cp = F.pt(s * .7, -s * .6); F.int(F.par(A, F.line(Bp, Cp)), F.par(Cp, F.line(A, Bp)), 0); return F.o; },
  hexa: (k, s) => { const F = fig([]), O = F.pt(0, 0), A = F.pt(s, 10), c = F.ci(O, A), cA = F.ci(A, O); F.int(c, cA, 0); F.int(c, cA, 1); const D = F.intPas(F.line(A, O), c, A), cD = F.ci(D, O); F.int(c, cD, 0); F.int(c, cD, 1); return F.o; },
  circ: k => { const F = fig(init('circ', k)); F.int(F.perp(F.mid(1, 2), 4), F.perp(F.mid(2, 3), 5), 0); return F.o; },
  tang: k => { const F = fig(init('tang', k)); F.int(3, F.ci(F.mid(1, 4), 1), 0); return F.o; },
  gravite: k => { const F = fig(init('gravite', k)); F.int(F.line(1, F.mid(2, 3)), F.line(2, F.mid(1, 3)), 0); return F.o; },
  sym: k => { const F = fig(init('sym', k)), p = F.perp(4, 3), H = F.int(p, 3, 0); F.intPas(p, F.ci(H, 4), 4); return F.o; },
  // bissectrice en A : cercle de centre A coupe [AB) et [AC) ; médiatrice des deux points
  inscrit: k => { const F = fig(init('inscrit', k)); const bis = (S, P, Q) => { const lP = F.line(S, P), lQ = F.line(S, Q), c = F.ci(S, P), X = F.intPas(lQ, c, S) /* provisoire */; return [lP, lQ, c]; };
    // construction par losange : point P' sur (AC) à la distance AB de A, du côté de C, puis médiatrice de [B P']
    const G0 = E.evalAll(F.o); const cote = (S, P, Q) => { const c = F.ci(S, P), l = F.line(S, Q), G = E.evalAll(F.o), I = E.inter(G.get(l), G.get(c)), q = G.get(Q); const i = Math.hypot(I[0].x - q.x, I[0].y - q.y) < Math.hypot(I[1].x - q.x, I[1].y - q.y) ? 0 : 1; const X = F.int(l, c, i); return F.line(S, F.mid(P, X)); };
    F.o.length = 6; const F2 = fig(init('inscrit', k)); const cote2 = (S, P, Q) => { const c = F2.ci(S, P), l = F2.line(S, Q), G = E.evalAll(F2.o), I = E.inter(G.get(l), G.get(c)), q = G.get(Q); const i = Math.hypot(I[0].x - q.x, I[0].y - q.y) < Math.hypot(I[1].x - q.x, I[1].y - q.y) ? 0 : 1; const X = F2.int(l, c, i); return F2.line(S, F2.mid(P, X)); };
    F2.int(cote2(1, 2, 3), cote2(2, 1, 3), 0); return F2.o; },
  ortho: k => { const F = fig(init('ortho', k)); F.int(F.perp(1, 5), F.perp(2, 6), 0); return F.o; },
  or: k => { const F = fig(init('or', k)), l = F.line(1, 2), p = F.perp(2, l), M = F.mid(1, 2), Cc = F.int(p, F.ci(2, M), 0), D = F.int(F.seg(1, Cc), F.ci(Cc, 2), 0); F.int(3, F.ci(1, D), 1); return F.o; },
  'm-losange': (k, s) => { const F = fig([]), A = F.pt(-s / 2, 30), Cp = F.pt(s / 2, 40), c1 = F.ci(A, Cp), c2 = F.ci(Cp, A); F.int(c1, c2, 0); F.int(c1, c2, 1); return F.o; },
  'm-droit': (k, s, u) => { const F = fig([]), A = F.pt(-s / 2, 30), Bp = F.pt(s / 2, 40), p = F.perp(A, F.line(A, Bp)), Cc = F.on(p, u || -0.7 * s); F.mid(Bp, Cc); return F.o; },
  'm-mediane': (k, s) => { const F = fig([]), A = F.pt(-s / 2, 30), Bp = F.pt(s / 2, 40), Cc = F.pt(0, -s * .6), M = F.mid(Bp, Cc); F.intPas(F.line(A, M), F.ci(M, A), A); return F.o; },
  'm-rect': (k, s) => { const F = fig([]), A = F.pt(-s / 2, 30), Bp = F.pt(s / 2, 40), l = F.line(A, Bp), M = F.mid(A, Bp), pA = F.perp(A, l), D = F.int(pA, F.ci(A, M), 0); F.int(F.perp(Bp, l), F.par(D, l), 0); return F.o; },
};
const essai = (id, objs, n) => { let ok = 0; const st = {}; for (let g = 1; g <= n; g++) { const r = E.runCheck(CH[id], objs, g * 7919 + 13); st[r.status] = (st[r.status] || 0) + 1; if (r.status === 'ok') ok++; } return [ok, st]; };
const N = +process.argv[2] || 300; let total = 0, refus = 0;
for (const id of Object.keys(C)) for (const [k, s, nom] of [[1, 180, 'ordinateur'], [0.46, 100, 'téléphone'], [0.46, 40, 'petite']]) {
  let objs; try { objs = C[id](k, s); } catch (e) { console.log(id, nom, 'CONSTRUCTION IMPOSSIBLE', e.message); continue; }
  const [ok, st] = essai(id, objs, N); total += N; refus += N - ok; if (ok < N) console.log('REFUS', id, nom, JSON.stringify(st)); }
for (const u of [-60, -120, 30]) { const [ok, st] = essai('m-droit', C['m-droit'](1, 180, u), N); total += N; refus += N - ok; if (ok < N) console.log('REFUS m-droit u =', u, JSON.stringify(st)); }
console.log('constructions justes :', total, 'vérifications,', refus, 'refus');

// diagnostic m-droit u = 30
{ const objs = C['m-droit'](1, 180, 30); for (let g = 1; g <= 300; g++) { const r = E.runCheck(CH['m-droit'], objs, g * 7919 + 13); if (r.status !== 'ok') { const G = E.evalAll(r.objs); console.log('diag', r.status, r.cand, r.objs.filter(o => o.t === 'pt').map(o => o.k + ':' + [G.get(o.id).x, G.get(o.id).y].map(v => v.toFixed(1)) + (o.u !== undefined ? ' u=' + o.u.toFixed(2) : '')).join(' | ')); break; } } }

// Figures FAUSSES posées à vue (tous points libres) : doivent rester refusées.
{ const faux = { equi: [[-90, 30], [90, 40], [2, -118]], carre: [[-90, 90], [90, 90], [90, -90], [-90, -90]], para: [[-100, 50], [80, 60], [130, -60], [-50, -70]],
    'm-losange': [[0, 0], [90, -156], [180, 0], [90, 156]], 'm-droit': [[0, 0], [200, 0], [0, -140], [100, -70]], 'm-rect': [[0, 0], [200, 0], [200, -100], [0, -100], [100, 0]] };
  let acc = 0, n = 0; for (const id in faux) { const objs = faux[id].map((p, i) => ({ id: i + 1, t: 'pt', k: 'free', x: p[0], y: p[1] })); for (let g = 1; g <= 100; g++) { n++; if (E.runCheck(CH[id], objs, g * 31 + 7).status === 'ok') acc++; } }
  // partage d'or : le point symétrique (BM = 0,618 AB) n'est plus accepté
  const F = fig(init('or', 1)), l = F.line(1, 2), p = F.perp(1, l), M = F.mid(1, 2), Cc = F.int(p, F.ci(1, M), 0), D = F.int(F.seg(2, Cc), F.ci(Cc, 1), 0); F.int(3, F.ci(2, D), 0); let so = 0; for (let g = 1; g <= 100; g++) if (E.runCheck(CH.or, F.o, g).status === 'ok') so++;
  // carré doublé (C sur A, D sur B) et maison avec E à l'intérieur
  const H = fig([]), A = H.pt(-90, 30), Bp = H.pt(90, 45), l2 = H.line(A, Bp), pA = H.perp(A, l2), Dd = H.int(pA, H.ci(A, Bp), 0), Cq = H.int(H.perp(Bp, l2), H.par(Dd, l2), 0), c1 = H.ci(Dd, Cq), c2 = H.ci(Cq, Dd), e0 = H.int(c1, c2, 0), e1 = H.int(c1, c2, 1); let mi = 0; for (let g = 1; g <= 100; g++) { const r = E.runCheck(CH['m-maison'], H.o, g); if (r.status === 'ok') mi++; }
  const G = E.evalAll(H.o), cr = id => { const a = G.get(Dd), b = G.get(Cq), q = G.get(id); return (b.x - a.x) * (q.y - a.y) - (b.y - a.y) * (q.x - a.x); };
  console.log('figures fausses acceptées :', acc, 'sur', n, '| or symétrique accepté :', so, '/100 | maison (les deux E construits) acceptée :', mi, '/100, E0 et A du même côté :', cr(e0) * cr(A) > 0); }
{ let ok = 0, n = 0; for (const k of [1, 0.46]) { const F = fig(init('parab', k)), M = F.on(3, 0.6), p = F.perp(M, 3), med = F.perp(F.mid(4, M), F.line(4, M)); F.int(p, med, 0); for (let g = 1; g <= 200; g++) { n++; if (E.runCheck(CH.parab, F.o, g).status === 'ok') ok++; } } console.log('parabole :', ok, '/', n); }
