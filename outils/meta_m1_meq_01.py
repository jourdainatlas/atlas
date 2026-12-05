"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 1 (Modules sur un anneau)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'modules et sous-modules', ['a-module'], ['module', 'sous-module', 'element-torsion']), (6, 7, 'morphismes et quotients', ['a-module'], ['module', 'sous-module']), (8, 9, 'modules libres', ['md-libres'], ['module-libre', 'base-module', 'rang-module']), (10, 12, 'modules noethériens', ['ac-noetheriens', 'ac-hilbert'], ['anneau-noetherien'])]
R = [('torsion', 'torsion', ['a-module'], ['sous-module-torsion']), ('Zorn', 'lemme de Zorn', ['o-zorn'], []), ('maximal', 'idéal maximal', ['o-zorn'], ['ideal-maximal']), ('annulateur', 'annulateur', ['a-module'], ['annulateur-module'])]
FOND = ['a-module']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
