"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 5 (Dualité)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 10, 'théorème de Hahn-Banach', ['f-hahn-banach'], ['dual-topologique']), (11, 12, 'opérateur adjoint', ['f-operateurs'], ['dual-topologique', 'norme-operateur']), (13, 16, 'bidual et réflexivité', ['f-hahn-banach'], ['dual-topologique']), (17, 24, 'convergence faible', ['f-hahn-banach', 'f-banach-steinhaus'], ['dual-topologique']), (25, 26, 'théorème de Riesz-Fréchet', ['f-riesz', 'f-hilbert'], ['espace-hilbert']), (27, 27, 'duaux des espaces de suites', ['f-riesz'], ['dual-topologique']), (28, 31, 'duaux des espaces Lp', ['lp-dual'], ['espace-Lp', 'dual-topologique'])]
R = [('Hilbert', 'espaces de Hilbert', ['f-hilbert'], ['espace-hilbert']), ('Banach-Steinhaus', 'Banach-Steinhaus', ['f-banach-steinhaus'], []), ('limite', 'limites de Banach', ['f-hahn-banach'], []), ('Schur', 'propriété de Schur', ['f-baire'], [])]
FOND = ['f-hahn-banach']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
