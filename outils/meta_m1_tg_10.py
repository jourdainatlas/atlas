"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 10 (Constructions à la règle et au compas)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 1, 'nombres constructibles', ['gc-corps-constructibles', 'gc-wantzel'], ['point-constructible']), (2, 4, 'polygones réguliers', ['gc-gauss-wantzel', 'gc-fermat'], ['point-constructible', 'polynome-cyclotomique']), (5, 5, 'trisection', ['gc-cube-trisection', 'gc-wantzel'], ['point-constructible', 'degre-extension'])]
R = [('trisect', "trisection de l'angle", ['gc-cube-trisection'], []), ('périodes', 'périodes de Gauss', ['gc-heptadecagone', 'gc-galois-cyclotomique'], []), ('zeta', "racines de l'unité", ['gc-cyclotomiques'], ['racine-nieme-unite'])]
FOND = ['gc-corps-constructibles']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
