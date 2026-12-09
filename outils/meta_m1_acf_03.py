"""Métadonnées proposées pour la feuille Master 1, UE Algèbre et calcul formel, chapitre 3 (Transformée de Fourier rapide et multiplication rapide)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'transformée de Fourier discrète', ['gc-cyclotomiques'], ['racine-unite']), (5, 7, 'transformée de Fourier et algèbre linéaire', ['gc-cyclotomiques'], ['racine-unite']), (8, 8, 'multiplication exacte', ['pol-principal'], []), (9, 10, 'programmation sur machine', ['pol-principal', 'gc-cyclotomiques'], [])]
R = [('corps fini|F_', 'corps finis', ['gs-corps-finis'], ['corps-fini'])]
FOND = ['gc-cyclotomiques']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
