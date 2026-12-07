"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 2 (Localisation et anneaux de valuation discrète)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'anneaux de fractions', ['ac-localisation', 'a-fractions'], ['partie-multiplicative', 'localise']), (4, 7, 'anneaux locaux', ['ac-locaux', 'ac-nakayama', 'ga-krull'], ['anneau-local']), (8, 10, 'valuations discrètes', ['ac-locaux', 'ac-principaux'], [])]
R = [('Nakayama', 'lemme de Nakayama', ['ac-nakayama'], []), ('spectre|Spec', 'spectre', ['ga-spectre'], ['spectre-premier'])]
FOND = ['ac-localisation']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
