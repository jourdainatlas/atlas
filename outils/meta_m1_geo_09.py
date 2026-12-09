"""Métadonnées proposées pour la feuille Master 1, UE Géométrie, chapitre 9 (Homologie, formes différentielles, Stokes et résidus)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'homologie simpliciale', ['hom', 'cw-surfaces'], ['groupe-homologie']), (5, 8, 'formes et intégration', ['gd-formes-varietes', 'dv-stokes'], ['forme-differentielle']), (9, 11, 'résidus', ['rs-theoreme', 'rs-residu'], ['residu'])]
R = []
FOND = ['hom']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
