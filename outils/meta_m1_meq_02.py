"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 2 (Produit tensoriel)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'produit tensoriel', ['ku-tenseur'], ['produit-tensoriel']), (4, 5, 'produit tensoriel de modules libres', ['ku-tenseur', 'md-libres'], ['produit-tensoriel', 'module-libre']), (6, 6, 'fonctorialité du produit tensoriel', ['ku-tenseur'], ['produit-tensoriel']), (7, 10, 'changement de base', ['ku-tenseur'], ['produit-tensoriel'])]
R = [('dual', 'dualité', ['v-dual'], []), ('Kronecker', 'produit de Kronecker', ['ku-tenseur'], [])]
FOND = ['ku-tenseur']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
