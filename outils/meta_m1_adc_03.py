"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 3 (Compacité, dimension finie, séparabilité)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 6, 'compacité séquentielle', ['me-compacite-sequentielle'], ['compact']), (7, 9, 'fonctions continues sur un compact', ['me-compacite-sequentielle', 'me-heine'], ['compact', 'homeomorphisme']), (10, 13, 'équivalence des normes', ['gd-equivalence'], ['normes-equivalentes', 'espace-dimension-finie']), (14, 14, 'séparabilité', ['me-topologie'], ['espace-separable']), (15, 15, 'nombre de Lebesgue', ['me-precompacts', 'me-heine'], ['nombre-lebesgue'])]
R = [('Hilbert', 'cube de Hilbert', ['me-compacite-sequentielle'], []), ('rayon spectral', 'rayon spectral', ['gd-equivalence'], ['norme-subordonnee']), ('isométrie', 'isométries', ['me-compacite-sequentielle'], ['isometrie'])]
FOND = ['me-compacite-sequentielle']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
