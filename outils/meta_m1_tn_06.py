"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 6 (Géométrie des nombres et finitude du groupe des classes)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 1, 'norme des idéaux', ['an-norme-ideal'], ['norme-ideal']), (2, 2, 'borne de Minkowski', ['an-petit-element', 'an-classes'], ['groupe-classes']), (3, 15, 'groupes de classes', ['an-classes', 'an-classes-z5'], ['groupe-classes'])]
R = [('Minkowski', 'borne de Minkowski', ['an-petit-element'], [])]
FOND = ['an-classes']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
