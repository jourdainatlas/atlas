// Commun aux deux activités de la sous-rubrique « Raisonner » (MEMO_atlas_activites.md §144) : niveaux, styles, mémoire du navigateur.
export const NIVEAUX = [['seconde', 'Seconde'], ['premiere', 'Première'], ['terminale', 'Terminale'], ['expertes', 'Maths expertes'], ['sup', 'Maths Sup']];
export const THEMES = [['fondements', 'Fondements'], ['algebre', 'Algèbre'], ['lineaire', 'Algèbre linéaire'], ['analyse', 'Analyse'], ['probabilites', 'Probabilités']];
export const cssRaison = `
/* Réponse juste : pastille verte pleine et bandeau teinté (demande de l'auteur, 29 nov. 2026). */
.activites-act .jeu .jeu-message.gagne { color: var(--encre); font-weight: 400; background: color-mix(in srgb, var(--tan) 10%, var(--surface)); border-top: 2px solid var(--tan); }
.activites-act .jeu .jeu-message.gagne::before { content: '✓ Juste'; display: inline-block; margin: 0 10px 2px 0; padding: 4px 13px; border-radius: 999px; background: var(--tan); color: var(--surface); font: 700 14px/1.2 var(--f-ui); letter-spacing: .02em; vertical-align: 1px; white-space: nowrap; }
/* « À retenir » et explications : même largeur que le bandeau du message, sans marge blanche autour (demande de l'auteur, 29 nov. 2026). */
.activites-act .jeu .er-retenir, .activites-act .jeu .cx-retenir, .activites-act .jeu .im-detail { margin: 0; padding: 12px 16px 14px; border-left: 0; border-top: 1px solid color-mix(in srgb, var(--tan) 35%, var(--filet)); background: color-mix(in srgb, var(--tan) 5%, var(--surface)); }
/* Réponse fausse : pastille rouge pleine, symétrique de la verte. Le vert et le rouge jugent la RÉPONSE du joueur ; ce qui est
   mathématiquement fautif dans l'énoncé (la ligne fautive de « Trouver l'erreur ») est marqué en ambre, jamais en rouge. */
.activites-act .jeu .jeu-message.faux { color: var(--encre); font-weight: 400; background: color-mix(in srgb, var(--rouge) 9%, var(--surface)); border-top: 2px solid var(--rouge); }
.activites-act .jeu .jeu-message.faux::before { content: '✗ Faux'; display: inline-block; margin: 0 10px 2px 0; padding: 4px 13px; border-radius: 999px; background: var(--rouge); color: var(--surface); font: 700 14px/1.2 var(--f-ui); letter-spacing: .02em; vertical-align: 1px; white-space: nowrap; }
.activites-act .jeu .im-reponses button.mauvais { background: var(--rouge); border-color: var(--rouge); color: var(--surface); box-shadow: none; opacity: 1; }
.activites-act .jeu .im-reponses button.mauvais * { color: var(--surface); }
.activites-act .jeu .im-reponses button.mauvais::before { content: '✗ '; font-weight: 700; }
.activites-act .jeu .er-lignes button.juste { border-color: var(--encre-3); opacity: .8; } .activites-act .jeu .er-lignes button.juste .etat { color: var(--encre-2); }
.activites-act .jeu .er-lignes button.faute { border-color: var(--sec); box-shadow: inset 4px 0 0 var(--sec); background: color-mix(in srgb, var(--sec) 12%, var(--surface)); }
.activites-act .jeu .er-lignes button.faute .etat { background: var(--tan); color: var(--surface); padding: 3px 11px; border-radius: 999px; font-weight: 700; white-space: nowrap; }
.activites-act .jeu .er-lignes button.faute .etat::before { content: '✓ '; }
.activites-act .jeu .im-reponses button.bon { background: var(--tan); border-color: var(--tan); color: var(--surface); box-shadow: none; opacity: 1; }
.activites-act .jeu .im-reponses button.bon::before { content: '✓ '; font-weight: 700; }
.activites-act .jeu button.oui .etat { background: var(--tan); color: var(--surface) !important; padding: 3px 11px; border-radius: 999px; font-weight: 700; white-space: nowrap; }
.activites-act .jeu button.oui .etat::before { content: '✓ '; }
.activites-act .jeu button.oui .etat { display: inline-block; width: fit-content; justify-self: start; align-self: flex-start; }
.activites-act .jeu .im-reponses button.bon * { color: var(--surface); }

.activites-act .jeu { --activites-jeu: var(--activites-raison); }
.activites-act .rz-niveaux { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }
.activites-act .bar.top { flex-direction: column; align-items: flex-start; gap: 8px; }
.activites-act .rz-niveaux[hidden] { display: none; }
/* Les boîtes internes de KaTeX (accents, fractions) débordent au-dessus de leur ligne et captaient les clics destinés à la ligne voisine. */
.activites-act .jeu .katex { pointer-events: none; }
.activites-act .rz-niveaux .rz-nom { font: 600 12.5px var(--f-ui); letter-spacing: .04em; text-transform: uppercase; color: var(--encre-3); margin-right: 2px; }
.activites-act label.rz-choix { display: flex; align-items: center; gap: 8px; flex: 1 1 320px; min-width: 0; max-width: 100%; }
.activites-act label.rz-choix select { flex: 1 1 auto; min-width: 0; width: 100%; max-width: 100%; text-overflow: ellipsis; }
@media (max-width: 640px) { .activites-act .jeu .rz-hasard { flex: 1 1 100%; } .activites-act label.rz-choix { flex: 1 1 100%; flex-direction: column; align-items: stretch; gap: 4px; } }
.activites-act .rz-niveaux .chip small { font-size: 11.5px; opacity: .7; margin-left: 3px; }
.activites-act .rz-fait { font: 700 12.5px var(--f-ui); color: var(--tan); border: 1.5px solid var(--tan); border-radius: 999px; padding: 1px 9px; margin-left: 8px; white-space: nowrap; vertical-align: 2px; }
.activites-act a.rz-cours { font: 500 13.5px var(--f-ui); margin-left: 10px; white-space: nowrap; }
`;
// Mémoire : { ordonner: { id: 1 + nombre d'intrus }, erreur: { id: nombre d'essais } }. Rien n'est envoyé.
const CLE = 'atlas-raisonner';
const tout = () => { try { const m = JSON.parse(localStorage.getItem(CLE) || '{}'); return m && typeof m === 'object' && !Array.isArray(m) ? m : {}; } catch (_) { return {}; } };
export const lireMemoire = quoi => tout()[quoi] || {};
// Garde la meilleure valeur : la plus grande si plusGrand, la plus petite sinon.
export function noterMemoire(quoi, id, valeur, plusGrand = true) { const m = tout(); if (!m[quoi] || typeof m[quoi] !== 'object' || Array.isArray(m[quoi])) m[quoi] = {}; const t = m[quoi]; if (!(id in t) || (plusGrand ? valeur > t[id] : valeur < t[id])) t[id] = valeur; try { localStorage.setItem(CLE, JSON.stringify(m)); } catch (_) {} }

// Filtres communs (§145) : niveau, puis thème pour Maths Sup. Rend les pièces visibles, les deux rangées de puces et les options de la liste, groupées.
export function filtrer(PIECES, niveau, theme) { return PIECES.filter(p => (niveau === 'tous' || p.niveau === niveau || (p.aussi || []).includes(niveau)) && (niveau !== 'sup' || theme === 'tous' || p.theme === theme)); }
export function pucesNiveaux(PIECES, niveau) { return [['tous', 'Tous']].concat(NIVEAUX).filter(([id]) => id === 'tous' || PIECES.some(p => p.niveau === id)).map(([id, nom]) => `<button type="button" class="chip" data-n="${id}" aria-pressed="${id === niveau}">${nom} <small>${id === 'tous' ? PIECES.length : PIECES.filter(p => p.niveau === id || (p.aussi || []).includes(id)).length}</small></button>`).join(''); }
export function pucesThemes(PIECES, theme) { const S = PIECES.filter(p => p.niveau === 'sup'); return '<span class="rz-nom">Maths Sup</span>' + [['tous', 'Tout']].concat(THEMES).filter(([id]) => id === 'tous' || S.some(p => p.theme === id)).map(([id, nom]) => `<button type="button" class="chip" data-t="${id}" aria-pressed="${id === theme}">${nom} <small>${id === 'tous' ? S.length : S.filter(p => p.theme === id).length}</small></button>`).join(''); }
export function options(V, niveau, theme, M) { const o = p => `<option value="${p.id}">${M[p.id] ? '✓ ' : ''}${p.nom}</option>`, g = (nom, L) => L.length ? `<optgroup label="${nom}">${L.map(o).join('')}</optgroup>` : '';
  if (niveau === 'tous') return NIVEAUX.map(([id, nom]) => g(nom, V.filter(p => p.niveau === id))).join('');
  if (niveau === 'sup' && theme === 'tous') return THEMES.map(([id, nom]) => g(nom, V.filter(p => p.theme === id))).join('');
  return V.map(o).join(''); }
// Tirage au hasard parmi les pièces visibles (§148) : de préférence une pièce pas encore faite, et jamais celle qui est affichée s'il y en a d'autres.
export function auHasard(V, P, M) { const autres = V.filter(p => p !== P), neuves = autres.filter(p => !M[p.id]), L = neuves.length ? neuves : autres; return L.length ? L[Math.floor(Math.random() * L.length)] : P; }
