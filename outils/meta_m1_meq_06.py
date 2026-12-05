"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 6 (Théorie des caractères)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'caractères', ['rp-caracteres'], ['caractere-representation']), (4, 7, "relations d'orthogonalité", ['rp-orthogonalite'], ['caractere-irreductible']), (8, 10, 'fonctions centrales', ['rp-classes'], ['fonction-centrale', 'table-caracteres']), (11, 18, 'tables de caractères', ['rp-classes', 'rp-caracteres'], ['table-caracteres'])]
R = [('régulière', 'représentation régulière', ['rp-reguliere'], ['representation-reguliere']), ('degré 1|linéaire', 'caractères linéaires', ['rp-lineaires'], ['caractere-lineaire']), ('mathfrak\\{S\\}_\\{3\\}', 'groupe S3', ['rp-s3'], []), ('mathfrak\\{S\\}_\\{4\\}', 'groupe S4', ['rp-s4'], [])]
FOND = ['rp-caracteres']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
