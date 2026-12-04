"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 7 (Corps de décomposition)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'plongements', ['gs-decomposition', 'gs-algebriques'], ['corps-rupture']), (3, 5, 'corps de décomposition', ['gs-decomposition'], ['corps-decomposition', 'corps-rupture']), (6, 8, 'extensions normales', ['gs-decomposition'], ['corps-decomposition', 'polynome-scinde']), (9, 9, 'vrai ou faux', ['gs-decomposition'], ['corps-decomposition', 'corps-rupture'])]
R = [('Eisenstein', "critère d'Eisenstein", ['pol-eisenstein'], []), ('cos', "racines de l'unité", ['gc-cyclotomiques'], ['racine-nieme-unite'])]
FOND = ['gs-decomposition']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
