"""Métadonnées proposées pour la feuille Master 1, UE Algèbre et calcul formel, chapitre 7 (Bases de Gröbner)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 6, 'ordres monomiaux et division', ['z-polynomes'], []), (7, 14, 'bases de Gröbner', ['ac-hilbert'], ['ideal']), (15, 19, 'calcul dans le quotient', ['ac-hilbert'], ['ideal']), (20, 26, 'systèmes polynomiaux', ['ac-hilbert', 'ga-nullstellensatz'], []), (27, 30, 'élimination et implicitation', ['ac-hilbert'], []), (31, 32, 'extrema', ['cdiff-lagrange'], ['multiplicateurs-lagrange'])]
R = []
FOND = ['ac-hilbert']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
