"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 8 (Courbes planes lisses)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'courbes et singularités', ['gd-sous-varietes'], ['sous-variete']), (6, 8, "points d'inflexion", ['gd-sous-varietes'], []), (9, 13, 'genre, formes et dualité', ['cw-euler', 'gd-sous-varietes'], ['surface-genre'])]
R = []
FOND = ['gd-sous-varietes']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
