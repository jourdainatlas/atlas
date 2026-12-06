"""Métadonnées proposées pour la feuille Master 1, UE Mathématiques avancées, chapitre 2 (Infinitude des nombres premiers)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'preuve d\'Euclide', ['z-division'], ['nombre-premier']), (6, 8, 'nombres de Fermat et de Mersenne', ['z-division'], ['nombre-fermat-entier', 'premiers-entre-eux']), (9, 10, 'preuve d\'Euler', ['nb-tnp'], ['fonction-compte-premiers'])]
R = [('Mersenne', 'nombres de Mersenne', [], []), ('Fermat', 'nombres de Fermat', [], ['nombre-fermat-entier'])]
FOND = ['z-division']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
