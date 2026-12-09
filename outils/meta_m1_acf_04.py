"""Métadonnées proposées pour la feuille Master 1, UE Algèbre et calcul formel, chapitre 4 (Euclide, restes chinois, interpolation)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, "algorithme d'Euclide", ['z-bezout', 'pol-principal'], ['pgcd']), (5, 6, 'restes chinois', ['ac-chinois', 'z-congruences'], []), (7, 8, 'interpolation', ['pol-principal'], []), (9, 10, 'reconstruction rationnelle', ['z-bezout'], [])]
R = []
FOND = ['z-bezout']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
