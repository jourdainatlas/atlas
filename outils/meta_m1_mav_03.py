"""Métadonnées proposées pour la feuille Master 1, UE Mathématiques avancées, chapitre 3 (Énumération et approximation des rationnels)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'arbre de Calkin-Wilf', ['q-denombrable'], ['denombrable']), (4, 6, 'Stern-Brocot et Farey', ['q-denombrable'], []), (7, 10, 'approximation des irrationnels', ['q-archimede'], [])]
R = [('Farey', 'suites de Farey', [], []), ('tiroirs', 'principe des tiroirs', ['n-fini'], [])]
FOND = ['q-denombrable']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
