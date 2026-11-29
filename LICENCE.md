# Licence

© 2026 Armand Jourdain.

## Contenu de l'atlas

Le contenu du site ATLAS, c'est-à-dire les fichiers du dossier
`contenu/` et les textes qu'ils produisent sur le site (fiches, énoncés, démonstrations, remarques,
définitions du lexique, organisation des graphes), est mis à disposition selon les termes de la
licence **Creative Commons Attribution - Pas d'utilisation commerciale - Partage dans les mêmes
conditions 4.0 International (CC BY-NC-SA 4.0)**.

Résumé : vous pouvez copier, redistribuer et adapter ce contenu, à condition

- de **citer l'auteur** (Armand Jourdain, « ATLAS »), d'indiquer la licence
  et de signaler les modifications ;
- de **ne pas en faire un usage commercial** ;
- de **partager vos adaptations sous la même licence**.

Ce résumé n'est pas la licence. Texte complet :
https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.fr

## Code

Les scripts de construction et le gabarit de la page (`construire.py`, `rendu.mjs`, `construire.sh`,
`gabarit.html`, `.github/workflows/publier.yml`) ne sont pas couverts par la licence ci-dessus :
tous droits réservés, sauf autorisation de l'auteur.

## Composants tiers

| Composant | Rôle | Licence |
|---|---|---|
| [KaTeX](https://katex.org) 0.16.22 | composition des formules ; sa feuille de style et ses polices sont incluses dans la page | MIT, © 2013-2020 Khan Academy et contributeurs ; la mention de licence figure dans la page |
| Polices Spectral et IBM Plex | typographie, servies par le site lui-même (`identite/polices/`, fichiers des paquets @fontsource) | SIL Open Font License 1.1 |
| [GoatCounter](https://www.goatcounter.com) | mesure d'audience anonyme, sans cookie ; script `count.js` (licence ISC) copié dans `identite/compteur.js` et servi par le site, sur le site publié seulement ; cité ici seulement, pas sur le site (choix de l'auteur) | EUPL 1.2, version légèrement modifiée (logiciel) ; service hébergé gratuit pour un usage non commercial |
| [PDF.js](https://mozilla.github.io/pdf.js/) 3.11.174 | lecteur des PDF de cours ; copie de `pdfjs-dist` dans `vendor/pdfjs-3.11.174/`, servie par le site | Apache 2.0, © Mozilla et contributeurs (texte dans `vendor/pdfjs-3.11.174/LICENSE`) |
| [Pyodide](https://pyodide.org) 314.0.6 | interpréteur Python de l'atelier Python, exécuté dans le navigateur ; copie dans `vendor/pyodide-314.0.6/`, servie par le site | Mozilla Public License 2.0 ; contient CPython, sous licence de la Python Software Foundation |
| NetworkX, PyYAML | utilisés seulement pour construire le site, non distribués | BSD-3-Clause, MIT |
| [animation-studio](https://github.com/i-afaqrashid/claude-animation-studio) 1.1.0 | moteur de rendu et de synthèse sonore des vidéos, copié dans `videos/presentation/engine/` ; sert seulement à fabriquer les vidéos, n'est pas servi par le site | MIT, © 2026 Afaq Rashid (texte dans `videos/presentation/engine/LICENSE`) |
| Polices Spectral, IBM Plex, GFS Didot et polices de KaTeX | copies dans `videos/presentation/fonts/`, pour composer les textes des vidéos ; non servies par le site | SIL Open Font License 1.1 (KaTeX : polices sous SIL OFL 1.1) |
