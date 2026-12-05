"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 3 (Modules de type fini sur un anneau principal)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 1, 'équivalence des matrices', ['md-pivot', 'md-smith'], ['forme-smith']), (2, 6, 'base adaptée', ['md-base-adaptee', 'md-sous-modules'], ['module-libre']), (7, 8, 'facteurs invariants', ['md-structure', 'md-unicite'], ['facteurs-invariants']), (9, 11, 'groupes abéliens de type fini', ['md-abeliens'], ['facteurs-invariants'])]
R = [('Smith', 'forme de Smith', ['md-smith'], ['forme-smith']), ('Bézout|pgcd', 'pgcd', ['ac-principaux'], [])]
FOND = ['md-structure']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
