"""Métadonnées proposées pour la feuille Master 1, UE Algèbre et calcul formel, chapitre 1 (Algorithmes, représentations et complexité)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'algorithmes sur les entiers', ['z-division', 'z-zn'], []), (6, 8, 'polynômes et récurrences', ['pol-principal', 'ar-asymptotique'], []), (9, 10, 'exponentiation rapide', ['z-zn'], [])]
R = [('pgcd|PGCD', 'pgcd', ['z-bezout'], ['pgcd'])]
FOND = ['z-division']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
