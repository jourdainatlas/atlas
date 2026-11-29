const { chromium } = require('playwright');
(async () => { const b = await chromium.launch();
  for (const [w, th] of [[1280, 'light'], [375, 'dark']]) { const cx = await b.newContext({ viewport: { width: w, height: 900 }, serviceWorkers: 'block' }); const p = await cx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
    const va = async id => { await p.goto('http://localhost:8765/#activites/parcours'); await p.goto('http://localhost:8765/#activites/' + id); await p.evaluate(t => document.documentElement.dataset.theme = t, th); await p.waitForTimeout(1300); };
    const photo = async nom => { await p.waitForTimeout(700); await p.locator('.activites-act .jeu').first().screenshot({ path: `/tmp/rz-${nom}-${w}.png` }); };
    // ordonner : bernoulli, ordre mêlé puis bon ordre
    await va('ordonner'); await p.selectOption('#od-piece', 'bernoulli'); await p.waitForTimeout(300);
    const poser = async ordre => { for (const id of ordre) { await p.locator(`#od-reserve li[data-id="${id}"], .od-zone li[data-id="${id}"][role="button"]`).first().click(); await p.waitForTimeout(80); } await p.locator('#od-verifier').click(); await p.waitForTimeout(200); return (await p.locator('#od-message').innerText()).replace(/\s+/g, ' ').slice(0, 150); };
    console.log(w, 'ordonner acbdef :', await poser(['a', 'c', 'b', 'd', 'e', 'f'])); await photo('ordonnerF'); await p.selectOption('#od-piece', 'rang'); await p.selectOption('#od-piece', 'bernoulli'); await p.waitForTimeout(200);
    console.log(w, 'ordonner acdebf :', await poser(['a', 'c', 'd', 'e', 'b', 'f'])); await photo('ordonner');
    await p.selectOption('#od-piece', 'loi-faible-sup'); await p.waitForTimeout(300); console.log(w, 'loi faible :', await poser(['a', 'b', 'c', 'd']));
    // erreur
    await va('erreur'); await p.selectOption('#er-piece', 'exp-complexe'); await p.waitForTimeout(300); await p.locator('#er-lignes button[data-i="0"]').click(); await photo('erreurF'); await p.locator('#er-lignes button[data-i="2"]').click(); await photo('erreur'); console.log(w, 'erreur :', (await p.locator('#er-message').innerText()).slice(0, 90));
    // contre-exemple
    await va('contre-exemple'); await p.selectOption('#cx-piece', 'injectif-surjectif'); await p.waitForTimeout(300); await p.locator('#cx-choix button[data-i="3"]').click(); await photo('contreF'); await p.locator('#cx-choix button[data-i="0"]').click(); await photo('contre'); console.log(w, 'contre :', (await p.locator('#cx-message').innerText()).slice(0, 90));
    // implication
    await va('implication'); await p.selectOption('#im-piece', 'zn-corps'); await p.waitForTimeout(300); await p.locator('#im-reponses button[data-r="e"]').click(); await photo('implication'); await p.selectOption('#im-piece', 'euler'); await p.waitForTimeout(300); await p.locator('#im-reponses button[data-r="a"], #im-reponses button').first().click(); await photo('implicationF'); console.log(w, 'implication :', (await p.locator('#im-message').innerText()).slice(0, 90));
    const r = await p.evaluate(() => ({ o: document.documentElement.scrollWidth - document.documentElement.clientWidth, kx: document.querySelectorAll('.kx-erreur, .katex-error').length })); console.log(w, JSON.stringify(r), errs.join('|') || 'aucune erreur'); await cx.close(); }
  await b.close(); })();
