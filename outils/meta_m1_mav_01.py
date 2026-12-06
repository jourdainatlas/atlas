"""Métadonnées proposées pour la feuille Master 1, UE Mathématiques avancées, chapitre 1 (Les entiers naturels)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'axiomes de Peano', ['n-peano', 'n-recdef', 'n-recurrence'], ['arithmetique-peano']), (3, 4, 'ordre sur les entiers', ['n-ordre'], ['bon-ordre']), (5, 6, 'ensembles finis', ['n-fini'], ['ensemble-fini', 'cardinal']), (7, 10, 'ensembles dénombrables', ['q-denombrable', 'r-cantor'], ['denombrable'])]
R = [('Fibonacci', 'suite de Fibonacci', ['n-recdef'], []), ('division euclidienne', 'division euclidienne', ['z-division'], []), ('Cantor-Bernstein', 'Cantor-Bernstein', ['r-cantor'], [])]
FOND = ['n-peano']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
