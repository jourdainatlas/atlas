"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 1 (Concepts fondamentaux de la théorie des groupes)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'sous-groupes et engendrement', ['a-sous-groupe', 'a-groupe'], ['sous-groupe', 'sous-groupe-engendre']), (5, 6, 'théorème de Lagrange', ['gs-lagrange', 'a-distingue'], ['classe-a-gauche', 'indice-sous-groupe']), (7, 10, "ordre d'un élément", ['gf-cycliques'], ['ordre-element', 'groupe-cyclique'])]
R = [('Fermat', 'nombres de Fermat', ['gf-multiplicatif', 'z-congruences'], []), ('SL', 'groupes de matrices', ['a-sous-groupe'], []), ('Sn|mathfrak\\{S\\}|\\\\Sn', 'groupe symétrique', ['v-permutations'], ['groupe-symetrique'])]
FOND = ['a-groupe']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
