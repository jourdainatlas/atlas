"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 10 (Cohomologie, formes holomorphes, périodes et jacobienne)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 6, 'cohomologie de de Rham', ['gd-de-rham'], ['cohomologie-de-rham']), (7, 10, 'formes holomorphes', ['gd-formes-varietes', 'ha-harmoniques'], ['forme-differentielle']), (11, 13, 'périodes et jacobienne', ['gd-de-rham', 'cw-surfaces'], [])]
R = []
FOND = ['gd-de-rham']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
