"""Métadonnées proposées pour la feuille Master 1, UE Algèbre et calcul formel, chapitre 5 (Corps finis et factorisation)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 1, 'corps finis', ['gs-corps-finis'], ['corps-fini']), (2, 3, 'factorisation en degrés distincts', ['gs-corps-finis', 'pol-irreductibles'], ['polynome-irreductible']), (4, 7, 'Cantor-Zassenhaus', ['gs-corps-finis', 'pol-irreductibles'], ['polynome-irreductible']), (8, 9, 'Berlekamp', ['gs-corps-finis', 'gc-reduction'], ['frobenius']), (10, 10, 'relèvement de Hensel', ['gc-reduction'], [])]
R = []
FOND = ['gs-corps-finis']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
