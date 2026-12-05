"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 5 (Représentations linéaires des groupes finis)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'représentations', ['rp-representations'], ['representation-groupe']), (5, 7, 'opérations sur les représentations', ['rp-representations'], ['representation-groupe']), (8, 8, 'théorème de Maschke', ['rp-maschke'], ['sous-representation', 'representation-irreductible']), (9, 9, 'lemme de Schur', ['rp-schur'], ['representation-irreductible'])]
R = [('irréductible', 'représentations irréductibles', ['rp-schur'], ['representation-irreductible']), ('régulière', 'représentation régulière', ['rp-representations'], ['representation-reguliere']), ('permutation', 'représentation de permutation', ['rp-representations'], ['representation-permutation'])]
FOND = ['rp-representations']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
