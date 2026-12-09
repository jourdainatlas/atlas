"""Métadonnées proposées pour la feuille Master 1, UE Algèbre et calcul formel, chapitre 6 (Tests de primalité)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'témoins et nombres de Carmichael', ['rq-fermat', 'z-zn'], []), (4, 6, 'tests probabilistes', ['rq-fermat'], []), (7, 8, 'nombres de Mersenne', ['rq-fermat', 'gc-fermat'], []), (9, 10, 'factorisation', ['z-premiers'], [])]
R = [('Fermat', 'nombres de Fermat', ['gc-fermat'], ['nombre-fermat-entier'])]
FOND = ['rq-fermat']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
