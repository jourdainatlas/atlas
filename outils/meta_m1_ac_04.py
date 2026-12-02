"""Métadonnées proposées pour la feuille Master 1, UE Analyse complexe, chapitre 4 (Application ouverte, Morera, argument)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'application ouverte', ['cf-ouverte'], []), (4, 4, 'inversion locale', ['cf-ouverte'], ['biholomorphe']), (5, 5, 'principe de réflexion', ['cx-zeros-isoles'], []), (6, 10, "principe de l'argument, Rouché", ['rs-argument', 'rs-rouche'], [])]
R = [('Rouché', 'théorème de Rouché', ['rs-rouche'], []), ('bijection holomorphe', 'biholomorphisme', ['cf-ouverte'], ['biholomorphe'])]
FOND = ['rs-argument']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
