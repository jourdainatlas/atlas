"""Métadonnées proposées pour la feuille Master 1, UE Mathématiques avancées, chapitre 4 (Construction des nombres réels)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'suites de Cauchy de rationnels', ['ar-cauchy'], ['suite-cauchy']), (5, 6, 'corps ordonnés', ['ar-corps', 'ar-archimede'], []), (7, 10, 'densité et complétude', ['ar-cauchy', 'ar-archimede'], [])]
R = [('irrationnel', 'irrationalité', ['q-irrationnel'], []), ('valeur absolue', 'valeur absolue', [], ['valeur-absolue'])]
FOND = ['ar-cauchy']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
