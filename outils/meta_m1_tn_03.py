"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 3 (Extensions entières et anneaux d'entiers)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 7, 'éléments entiers', ['an-entiers'], ['entier-algebrique']), (8, 12, 'clôture intégrale', ['an-entiers'], []), (13, 17, 'corps quadratiques', ['an-quadratiques'], ['anneau-entiers'])]
R = [('factoriel', 'anneau factoriel', ['ac-factoriels'], ['anneau-factoriel'])]
FOND = ['an-entiers']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
