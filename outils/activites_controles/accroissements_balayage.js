const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://localhost:8765/#activites/accroissements'); await p.waitForTimeout(1500);
  const regle = async (a, bb) => p.evaluate(([a, bb]) => { const A = document.querySelector('#af-a'), B = document.querySelector('#af-b'); const set = (e, v) => { e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); };
    set(A, -100); set(B, bb); set(A, a); }, [a, bb]);
  const lire = async () => { await p.waitForTimeout(40); return p.evaluate(() => [document.querySelector('#af-av').textContent, document.querySelector('#af-bv').textContent, document.querySelector('#af-c').textContent, document.querySelector('#af-verdict').textContent]); };
  let pb = 0, n = 0;
  // |x| : tous les réglages a < 0 < b par pas de 0,05 sur [-2,4 ; 2,4]
  await p.locator('#af-fn .chip').nth(3).click();
  for (let i = -48; i < 0; i += 1) for (let j = 1; j <= 48; j += (i % 4 ? 7 : 1)) { await regle(i / 20, j / 20); const r = await lire(); n++; if (r[2] !== 'aucun' || !/pas dérivable en 0/.test(r[3])) { pb++; if (pb < 5) console.log('PB abs', i / 20, j / 20, r); } }
  await regle(0, 2); console.log('abs [0;2]', (await lire()).slice(2)); await regle(-2, -0.5); console.log('abs [-2;-0,5]', (await lire()).slice(2));
  console.log('|x| :', n, 'réglages,', pb, 'faux');
  // sinus : comparaison au nombre exact de solutions
  await p.locator('#af-fn .chip').nth(2).click(); let ns = 0, ps = 0;
  const exact = (a, bb) => { const m = (Math.sin(bb) - Math.sin(a)) / (bb - a), t = Math.acos(m), R = new Set(); for (let k = -4; k <= 4; k++) for (const c of [t + 2 * k * Math.PI, -t + 2 * k * Math.PI]) if (c > a + 1e-9 && c < bb - 1e-9) R.add(c.toFixed(7)); return R.size; };
  const cas = [[-0.1, 0.2], [-6.7, 1.4], [-5.55, 4.55]]; for (let i = -136; i < 136; i += 9) for (let j = i + 2; j <= 136; j += 11) cas.push([i / 20, j / 20]);
  for (const [a, bb] of cas) { await regle(a, bb); const r = await lire(); ns++; const k = r[2] === 'aucun' ? 0 : r[2].split(';').length; if (k !== exact(a, bb)) { ps++; if (ps < 6) console.log('PB sin', a, bb, r[2], exact(a, bb)); } }
  console.log('sin :', ns, 'réglages,', ps, 'faux ; exemple (-0,1 ; 0,2) :'); await regle(-0.1, 0.2); console.log((await lire()).slice(2));
  // x^3 - 3x et x^2 : échantillon
  for (const [fn, sol] of [[0, (a, bb) => { const m = bb * bb + a * bb + a * a - 3, t = Math.sqrt((m + 3) / 3); return [-t, t].filter(c => c > a + 1e-9 && c < bb - 1e-9).length; }], [1, () => 1]]) { await p.locator('#af-fn .chip').nth(fn).click(); let k = 0, e = 0;
    for (let i = -48; i < 48; i += 5) for (let j = i + 2; j <= 48; j += 7) { await regle(i / 20, j / 20); const r = await lire(); k++; const c = r[2] === 'aucun' ? 0 : r[2].split(';').length; if (c !== sol(i / 20, j / 20)) { e++; if (e < 4) console.log('PB', fn, i / 20, j / 20, r[2]); } } console.log('fn', fn, k, 'réglages,', e, 'faux'); }
  console.log(errs.join('|') || 'aucune erreur de page'); await b.close();
})();
