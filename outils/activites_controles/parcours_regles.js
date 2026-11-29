const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const cx = await b.newContext({ viewport: { width: 390, height: 800 }, serviceWorkers: 'block' }); const p = await cx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route(u => u.href.includes('activites/serie.js'), async r => { console.log('route', r.request().url().slice(-40)); let t = fs.readFileSync('site/activites/serie.js', 'utf8'); const a = 'S.filter((x, k) => reponses[k] === x.bon).length'; if (t.split(a).length !== 3) console.log('motif absent'); t = t.split(a).join('(window.__bons ?? ' + a + ')'); await r.fulfill({ body: t, contentType: 'text/javascript' }); });
  const etat = async () => { await p.goto('http://localhost:8765/#activites/parcours'); await p.waitForTimeout(900); return p.locator('#pc-etapes li').evaluateAll(L => L.map(l => l.querySelector('.etat').textContent).join(' | ')); };
  await p.goto('http://localhost:8765/#activites/parcours'); await p.waitForTimeout(1200); await p.evaluate(() => { localStorage.clear(); sessionStorage.clear(); }); await p.reload(); await p.waitForTimeout(1000);
  await p.locator('#pc-niveaux button, .activites-act .chip, .activites-act button').filter({ hasText: 'Première' }).first().click(); await p.waitForTimeout(400);
  const jouer = async (bons, depuis) => { if (depuis) { await p.goto('http://localhost:8765/#activites/parcours'); await p.waitForTimeout(800); await p.locator('#pc-etapes a[data-etape="serie"]').click(); } else { await p.goto('http://localhost:8765/#activites/accroissements'); await p.waitForTimeout(300); await p.goto('http://localhost:8765/#activites/serie'); } await p.waitForTimeout(1200);
    await p.evaluate(v => window.__bons = v, bons); await p.locator('#sr-depart').click(); for (let i = 0; i < 10; i++) { await p.locator('#sr-choix button').first().click(); await p.waitForTimeout(60); } await p.waitForTimeout(300); return (await p.locator('#sr-message').innerText()).replace(/\n/g, ' ').slice(-170); };
  console.log('hors parcours, 10/10 :', await jouer(10, false)); console.log('  →', await etat());
  console.log('parcours, 6/10 :', await jouer(6, true)); console.log('  →', await etat());
  console.log('parcours, 7/10 :', await jouer(7, true)); console.log('  →', await etat());
  // démonstration du jour sans intrus : résolue par les dépendances lues dans le module ? On vérifie seulement le message en forçant l'ordre écrit.
  console.log(errs.join('|') || 'aucune erreur'); await b.close(); })();
