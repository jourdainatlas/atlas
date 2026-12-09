"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 1 (Variétés différentiables réelles)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'atlas et structures', ['gd-varietes', 'gd-exemples-varietes'], ['variete-differentiable', 'atlas']), (5, 9, 'produits et quotients', ['gd-exemples-varietes', 'rv-projectif'], ['tore', 'espace-projectif-reel']), (10, 13, 'sous-variétés et espace tangent', ['gd-sous-varietes', 'gd-espace-tangent'], ['espace-tangent'])]
R = [('inversion locale', 'inversion locale', ['gd-inversion-locale'], [])]
FOND = ['gd-varietes']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
