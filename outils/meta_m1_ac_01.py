"""Métadonnées proposées pour la feuille Master 1, UE Analyse complexe, chapitre 1 (Fonctions holomorphes et séries entières)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 10, 'équations de Cauchy-Riemann', ['cx-holomorphe'], ['holomorphe']), (11, 15, 'séries entières', ['cx-series-entieres', 'cx-derivation-series'], ['serie-entiere'])]
R = [('exp|cos|sin', 'exponentielle complexe', ['cx-exponentielle'], []), ('rayon de convergence', 'rayon de convergence', ['cx-series-entieres'], ['serie-entiere']), ('Abel', "théorème d'Abel", ['cx-series-entieres'], [])]
FOND = ['cx-holomorphe']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
