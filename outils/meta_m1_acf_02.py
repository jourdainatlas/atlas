"""Métadonnées proposées pour la feuille Master 1, UE Algèbre et calcul formel, chapitre 2 (Diviser pour régner)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'récurrences', ['ar-asymptotique'], []), (3, 5, 'multiplications rapides', ['pol-principal', 'ar-asymptotique'], []), (6, 7, 'programmation sur machine', ['pol-principal'], []), (8, 10, 'tri et sélection', ['ar-asymptotique'], [])]
R = []
FOND = ['ar-asymptotique']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
