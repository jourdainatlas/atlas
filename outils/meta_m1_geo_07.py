"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 7 (Triangulations, caractéristique d'Euler-Poincaré et formule de Riemann-Hurwitz)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, "caractéristique d'Euler", ['sc-triangulations', 'cw-euler', 'sc-classification'], ['triangulation-surface', 'surface-genre']), (6, 12, 'Riemann-Hurwitz', ['sc-surfaces', 'cw-euler'], ['surface-genre'])]
R = []
FOND = ['cw-euler']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
