const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const cx = await b.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' }); const p = await cx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  const va = async id => { await p.goto('http://localhost:8765/#activites/accroissements'); await p.goto('http://localhost:8765/#activites/' + id); await p.waitForTimeout(1300); };
  const regle = (sel, v) => p.evaluate(([sel, v]) => { const e = document.querySelector(sel); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); e.dispatchEvent(new Event('change', { bubbles: true })); }, [sel, v]);
  const txt = async sel => { await p.waitForTimeout(50); return (await p.locator(sel).innerText()).replace(/\s+/g, ' '); };
  // SUITES : rang exact en entiers, comparé au verdict
  await va('suites'); let n = 0, faux = 0;
  const exact = (U0, R, V0, Q) => { const d = j => BigInt(V0) * BigInt(Q) ** BigInt(j) > BigInt(U0 + j * R) * 100n ** BigInt(j); let M = 0; for (let j = 0; j < 400; j++) if (!d(j)) M = j + 1; return M; };
  const cas = [[485, 60, 500, 110], [315, -300, 10, 150], [0, 100, 500, 110], [500, 100, 1000, 105], [-1000, 50, 5, 119], [500, 300, 50, 120]];
  for (let i = 0; i < 260; i++) cas.push([Math.round((Math.random() * 20 - 10) * 20) * 5, Math.round((Math.random() * 3) * 20) * 5, Math.round((Math.random() * 10) * 20) * 5 + 5, 101 + Math.floor(Math.random() * 99)]);
  for (const [U0, R, V0, Q] of cas) { await regle('#sg-u0', U0 / 100); await regle('#sg-r', R / 100); await regle('#sg-v0', V0 / 100); await regle('#sg-q', Q / 100); const t = await txt('#sg-verdict'), M = exact(U0, R, V0, Q); n++;
    const lu = /dès le rang 0/.test(t) ? 0 : (t.match(/à partir du rang (\d+)/) || [])[1]; if (M < 380 && String(lu) !== String(M)) { faux++; if (faux < 5) console.log('PB suites', U0, R, V0, Q, 'exact', M, '|', t); } }
  console.log('suites :', n, 'réglages,', faux, 'faux'); await regle('#sg-u0', 0); await regle('#sg-r', 0.5); await regle('#sg-v0', 1); await regle('#sg-q', 0.5); await regle('#sg-n', 12); console.log('  v12 =', await txt('#sg-vn'));
  // TAYLOR : 1/(1 − x) en x = −1
  await va('taylor'); await p.locator('#ty-fn .chip').nth(4).click(); await regle('#ty-x', -1); console.log('taylor x=-1 :', await txt('#ty-verdict')); await regle('#ty-x', -1.5); console.log('taylor x=-1,5 :', (await txt('#ty-verdict')).slice(0, 70));
  // EULER : k = −3, N = 3
  await va('euler'); await regle('#eu-k', -3); await regle('#eu-n', 3); console.log('euler :', await txt('#eu-verdict')); await regle('#eu-n', 4); console.log('euler N=4 :', (await txt('#eu-verdict')).slice(0, 90));
  // TOILE : affine, a = 1
  await va('toile-suite'); await p.locator('#ts-fn .chip').nth(0).click(); await regle('#ts-p', 1); console.log('toile a=1 :', await txt('#ts-l'), '|', await txt('#ts-d'), '|', (await txt('#ts-verdict')).slice(0, 80));
  // MONTY : p = 1, porte 3 ; p = 0, porte 2
  await va('monty-hall'); const obs = await p.locator('#mh-obs button, #mh-obs .chip').allTextContents(); console.log('monty boutons', obs.join('/'));
  for (const [pp, k] of [[1, 2], [0, 1]]) { await regle('#mh-p', pp); await p.locator('#mh-obs button, #mh-obs .chip').nth(k).click(); console.log('monty p=' + pp, ':', await txt('#mh-pg'), '|', await txt('#mh-verdict')); }
  // MATRICE : identité
  await va('matrice'); await p.locator('#mx-ex .chip', { hasText: /identité/i }).first().click(); await p.locator('#mx-dir').check(); console.log('matrice I :', await txt('#mx-vp')); await p.locator('#mx-fig').screenshot({ path: '/tmp/mx.png' });
  // DOMINOS : 49 tailles, mode coins
  await va('dominos'); let bad = 0; for (let L = 2; L <= 8; L++) for (let K = 2; K <= 8; K++) { await p.selectOption('#do-l', String(L)); await p.selectOption('#do-c', String(K)); await p.selectOption('#do-mode', 'coins'); await p.waitForTimeout(30); const note = await txt('#do-message'); await p.locator('#do-verdict').click(); const v = await txt('#do-message');
      const ote = await p.evaluate(() => [...document.querySelectorAll('#do-plateau button')].map((x, i) => x.disabled || x.classList.contains('ote') ? i : -1).filter(i => i >= 0)); const pair = (L + K) % 2 === 0;
      if (pair !== /^Non|aucun pavage|impossible/i.test(v) || pair === /couleurs différentes/.test(note)) { bad++; if (bad < 4) console.log('PB dominos', L, K, '|', note.slice(0, 60), '|', v.slice(0, 80), ote); } }
  console.log('dominos : 49 tailles,', bad, 'incohérences'); await p.selectOption('#do-l', '4'); await p.selectOption('#do-c', '3'); await p.selectOption('#do-mode', 'coins'); await p.locator('#do-verdict').click(); console.log('  4×3 :', (await txt('#do-message')).slice(0, 110));
  // POLYOMINOS : listes dans de petits cadres ; croix 2 × 2
  await va('polyominos'); const modes = await p.locator('#po-mode option').evaluateAll(O => O.map(o => [o.value, o.textContent])); const formes = await p.locator('#po-forme option').evaluateAll(O => O.map(o => o.value)); let pp = 0, tot = 0;
  for (const [m] of modes.filter(x => x[0].startsWith('liste'))) for (const f of formes) for (const [L, C] of [[2, 2], [3, 4], [5, 6], [4, 5], [6, 6]]) { await p.selectOption('#po-mode', m); await p.selectOption('#po-forme', f); await p.selectOption('#po-l', String(L)); await p.selectOption('#po-c', String(C)); await p.locator('#po-neuf').click(); await p.waitForTimeout(60); tot++;
      const r = await p.evaluate(() => ({ cases: document.querySelectorAll('#po-plateau [data-i], #po-plateau .case, #po-plateau button').length, reste: document.querySelector('#po-reste').textContent, pieces: document.querySelectorAll('#po-pieces button, #po-pieces [data-k]').length, msg: document.querySelector('#po-message').textContent, info: document.querySelector('#po-info').textContent }));
      if (/Réussi/.test(r.msg)) { pp++; console.log('PB poly', m, f, L, C, JSON.stringify(r).slice(0, 200)); } if (tot <= 3 || /pas réussi/.test(r.info)) console.log('  ', m, f, L + '×' + C, '→ reste', r.reste, '|', r.info.slice(0, 120)); }
  console.log('polyominos listes :', tot, 'réglages,', pp, 'victoires indues');
  await p.selectOption('#po-mode', 'tfjm'); await p.selectOption('#po-forme', 'croix'); await p.selectOption('#po-l', '2'); await p.selectOption('#po-c', '2'); await p.locator('#po-neuf').click(); await p.waitForTimeout(200); console.log('croix 2×2 :', await txt('#po-reste'), '|', (await txt('#po-message')).slice(0, 80), '|', (await txt('#po-info')).slice(0, 120));
  // NOMBRE E
  await va('nombre-e'); console.log('nombre e :', (await txt('#ne-tab')).slice(0, 200));
  console.log(errs.join('|') || 'aucune erreur de page'); await b.close(); })();
