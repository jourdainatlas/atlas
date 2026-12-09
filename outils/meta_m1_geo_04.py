"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 4 (Fibrés holomorphes)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'fibrés holomorphes et formes', ['gd-fibre-tangent', 'v-formes-alternees'], ['fibre-tangent']), (5, 7, "fibrés en droites de l'espace projectif", ['gd-fibre-tangent', 'rv-projectif'], []), (8, 13, 'fibrés vectoriels réels', ['gd-fibre-tangent', 'gd-orientation'], [])]
R = []
FOND = ['gd-fibre-tangent']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
