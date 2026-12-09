"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 5 (Diviseurs et groupe de Picard)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'diviseurs de la sphère', ['rs-singularites'], ['meromorphe']), (6, 10, 'diviseurs sur un tore', ['rs-singularites', 'rv-tore'], ['tore'])]
R = []
FOND = ['rs-singularites']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
