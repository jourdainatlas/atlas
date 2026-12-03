"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 4 (Complétude et espaces de Banach)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'espaces complets', ['me-cauchy'], ['espace-complet', 'suite-cauchy']), (4, 12, 'espaces de Banach', ['f-evn', 'lp-completude'], ['banach']), (13, 16, 'séries absolument convergentes', ['f-evn', 'f-operateurs'], ['banach', 'serie-absolument-convergente']), (17, 17, 'point fixe', ['gd-point-fixe'], ['contractante']), (18, 27, 'théorème de Baire', ['f-baire', 'f-banach-steinhaus'], ['banach'])]
R = [('Banach-Steinhaus', 'Banach-Steinhaus', ['f-banach-steinhaus'], []), ('quotient', 'espace quotient', ['f-evn'], []), ('application ouverte|graphe fermé', 'application ouverte', ['f-application-ouverte'], ['application-ouverte']), ('Fourier', 'séries de Fourier', ['fo-dirichlet'], []), ('Tietze', 'théorème de Tietze', ['me-topologie'], []), ('complété', 'complété', ['me-cauchy'], ['espace-complet'])]
FOND = ['f-evn']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
