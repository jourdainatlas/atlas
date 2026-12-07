"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 8 (Fonctions zêta et L)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'produits eulériens', ['nb-euler'], ['produit-euler']), (4, 8, 'fonction zêta', ['nb-zeta', 'nb-sommation'], ['fonction-zeta']), (9, 10, 'fonctions zêta de Dedekind et L', ['nb-euler', 'an-norme-ideal'], [])]
R = [('Möbius', 'fonction de Möbius', [], [])]
FOND = ['nb-zeta']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
