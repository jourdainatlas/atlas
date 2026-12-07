"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 7 (Unités des corps de nombres)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'plongement logarithmique', ['an-unites', 'md-sous-modules'], []), (3, 6, 'théorème des unités', ['an-unites'], []), (7, 9, 'équation de Pell-Fermat', ['an-unites', 'an-quadratiques'], []), (10, 10, 'unités cyclotomiques', ['an-unites', 'gc-cyclotomiques'], ['racine-nieme-unite'])]
R = []
FOND = ['an-unites']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
