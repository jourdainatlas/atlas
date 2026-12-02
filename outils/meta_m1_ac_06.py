"""Métadonnées proposées pour la feuille Master 1, UE Analyse complexe, chapitre 6 (Suites, produits, intégrales)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 9, 'suites de fonctions holomorphes', ['nb-weierstrass', 'cf-montel'], []), (10, 10, 'produits infinis', ['nb-euler'], []), (11, 14, 'intégrales à paramètre', ['cx-holomorphe'], []), (15, 16, 'fonction Gamma', ['nb-euler'], [])]
R = [('Hurwitz', 'théorème de Hurwitz', ['cf-hurwitz'], []), ('Montel', 'théorème de Montel', ['cf-montel'], []), ('\\\\Gamma', 'fonction Gamma', ['nb-euler'], [])]
FOND = ['nb-weierstrass']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
