"""Métadonnées proposées pour la feuille Master 1, UE Analyse complexe, chapitre 2 (Formule de Cauchy)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, "intégrale le long d'un chemin", ['cx-integrale-chemin'], ['chemin-c1-morceaux', 'longueur-chemin']), (5, 9, 'indice', ['cx-integrale-chemin', 'rs-indice'], ['indice-lacet']), (10, 14, 'primitives', ['cx-integrale-chemin'], ['chemin-c1-morceaux']), (15, 16, 'théorème de Cauchy', ['cx-goursat', 'cx-cauchy-convexe'], []), (17, 21, 'formule de Cauchy', ['cx-formule-cauchy'], []), (22, 24, 'analyticité', ['cx-analytique'], []), (25, 31, 'logarithme complexe', ['cx-exponentielle'], ['logarithme-holomorphe'])]
R = [('harmonique', 'fonctions harmoniques', ['cx-holomorphe'], []), ('Log|logarithme', 'logarithme complexe', ['cx-exponentielle'], ['logarithme-holomorphe'])]
FOND = ['cx-formule-cauchy']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
