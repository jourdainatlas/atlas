const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const cx = await b.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' }); const p = await cx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  const U = 'http://localhost:8765/#activites/parcours';
  const etat = async () => (await p.locator('#pc-etapes li').evaluateAll(L => L.map(l => l.classList.contains('fait') ? 1 : 0).join(''))) + ' pastille:' + await p.evaluate(() => { majParcours(); return document.querySelector('#tete-parcours').dataset.signe; });
  const classe = async n => { await p.locator('#pc-niveaux button', { hasText: n }).first().click(); await p.waitForTimeout(300); };
  await p.goto(U); await p.waitForTimeout(1200);
  // mémoire à l'ancien format : Maths Sup, compte du jour fait au niveau 2, erreur faite
  await p.evaluate(() => { localStorage.clear(); const [y, m, d] = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Paris', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date()).split('-').map(Number), j = Math.round((Date.UTC(y, m - 1, d) - Date.UTC(2026, 0, 1)) / 864e5);
    localStorage.setItem('atlas-parcours', JSON.stringify({ niveau: 'sup', jour: j, faits: { erreur: true } })); localStorage.setItem('atlas-compte-est-bon', JSON.stringify({ jour: j, faits: { 1: 4 } })); });
  await p.reload(); await p.waitForTimeout(1200); console.log('ancienne mémoire, Sup      :', await etat());
  await classe('Terminale'); console.log('Terminale                  :', await etat());
  const r = await p.evaluate(async () => { const J = await import('/activites/jour.js'); return [J.validerCompte(0), J.validerCompte(1), J.valider('serie', 'sup'), J.valider('implication')]; }); console.log('validerCompte(0), (1), série pour sup, implication :', r.join(' '));
  await classe('Première'); console.log('Première                   :', await etat());
  await classe('Maths Sup'); console.log('retour Sup                 :', await etat());
  await classe('Terminale'); console.log('retour Terminale           :', await etat());
  await p.reload(); await p.waitForTimeout(1000); console.log('après rechargement         :', await etat());
  await p.evaluate(() => { const m = JSON.parse(localStorage.getItem('atlas-parcours')); m.jour -= 1; localStorage.setItem('atlas-parcours', JSON.stringify(m)); }); await p.reload(); await p.waitForTimeout(1000); console.log('lendemain, Terminale       :', await etat()); await classe('Maths Sup'); console.log('lendemain, Sup             :', await etat());
  await p.evaluate(() => localStorage.setItem('atlas-parcours', '{"niveau":"sup","jour":"x","faits":[],"parNiveau":7}')); await p.reload(); await p.waitForTimeout(1000); console.log('mémoire abîmée             :', await etat());
  console.log(errs.join('|') || 'aucune erreur'); await b.close(); })();
