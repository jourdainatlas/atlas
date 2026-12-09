"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 2 (Variétés analytiques complexes et surfaces de Riemann)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'holomorphie à plusieurs variables', ['cx-analytique', 'cf-maximum'], ['holomorphe']), (6, 13, 'surfaces de Riemann et espaces projectifs', ['gd-varietes', 'gd-orientation'], ['atlas'])]
R = [('Liouville', 'théorème de Liouville', ['cf-maximum'], [])]
FOND = ['cx-analytique']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
