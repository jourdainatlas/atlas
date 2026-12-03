"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 7 (Espace de Schwartz et Fourier)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'fonctions test', ['ds-test'], ['fonction-test']), (3, 9, 'espace de Schwartz', ['ds-test'], []), (10, 11, 'opérateurs continus', ['ds-test', 'fo-transformee'], []), (12, 15, 'transformée de Fourier', ['fo-transformee', 'fo-inversion'], ['transformee-fourier'])]
R = [('Plancherel', 'formule de Plancherel', ['fo-plancherel'], []), ('Poisson', 'formule sommatoire de Poisson', ['fo-poisson'], []), ('chaleur', 'équation de la chaleur', ['fo-transformee'], ['noyau-chaleur'])]
FOND = ['ds-test']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
