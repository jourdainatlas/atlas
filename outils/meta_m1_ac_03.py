"""Métadonnées proposées pour la feuille Master 1, UE Analyse complexe, chapitre 3 (Liouville, maximum, zéros isolés)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 7, 'inégalités de Cauchy, Liouville', ['cx-liouville'], ['inegalites-cauchy']), (8, 15, 'principe du maximum', ['cf-maximum'], []), (16, 23, 'zéros isolés', ['cx-zeros-isoles'], []), (24, 27, 'singularités éliminables', ['rs-singularites'], ['singularite-isolee'])]
R = [('Schwarz', 'lemme de Schwarz', ['cf-schwarz'], ['automorphismes-disque']), ('Liouville', 'théorème de Liouville', ['cx-liouville'], [])]
FOND = ['cx-liouville']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
