"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 2 (Approximation et Plancherel)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'parties denses', ['lp-densite'], ['partie-dense']), (3, 6, 'régularisation', ['lp-densite', 'lp-young'], ['noyau-regularisant', 'produit-convolution']), (7, 13, 'transformée de Fourier', ['fo-transformee'], ['transformee-fourier']), (14, 15, 'théorème de Plancherel', ['fo-plancherel'], ['transformee-fourier'])]
R = [('Riemann-Lebesgue', 'lemme de Riemann-Lebesgue', ['fo-transformee'], []), ('inversion', "formule d'inversion", ['fo-inversion'], []), ('Weierstrass', 'théorème de Weierstrass', ['fc-weierstrass'], []), ('translation', 'continuité des translations', ['lp-densite'], [])]
FOND = ['fo-transformee']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
