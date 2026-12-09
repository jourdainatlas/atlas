"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 3 (Morphismes, automorphismes, tores et fonctions méromorphes)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'homographies', ['cf-automorphismes'], []), (6, 8, 'automorphismes', ['cf-automorphismes', 'cf-ouverte'], []), (9, 11, 'tores et fonctions elliptiques', ['rv-tore', 'rs-singularites'], ['tore', 'meromorphe'])]
R = [('résidu', 'résidus', ['rs-residu'], ['residu'])]
FOND = ['cf-automorphismes']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
