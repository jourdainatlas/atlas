"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 8 (Distributions tempérées)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'distributions tempérées', ['ds-distributions', 'ds-exemples'], ['distribution', 'valeur-principale']), (3, 10, 'opérations par transposition', ['ds-derivation', 'ds-multiplication'], ['derivee-distribution']), (11, 14, 'convergence des distributions', ['ds-distributions'], ['distribution']), (15, 17, 'convolution', ['ds-convolution'], ['produit-convolution'])]
R = [('Dirac|\\\\delta', 'masse de Dirac', ['ds-exemples'], ['masse-dirac']), ('Fourier|\\\\Fou', 'transformée de Fourier', ['fo-transformee'], ['transformee-fourier']), ('chaleur', 'noyau de la chaleur', ['ds-convolution'], ['noyau-chaleur']), ('Sobolev', 'espaces de Sobolev', ['fo-plancherel'], []), ('élémentaire', 'solution élémentaire', ['ds-laplacien'], [])]
FOND = ['ds-distributions']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
