"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 10 (Espaces symplectiques)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'bases symplectiques', ['v-formes-alternees'], ['forme-bilineaire']), (3, 5, 'groupes symplectiques', ['v-formes-alternees', 'v-det-matrice'], []), (6, 7, 'demi-espace de Siegel', ['v-formes-alternees'], []), (8, 8, 'pfaffien', ['v-det-matrice', 'v-formes-alternees'], [])]
R = [('déterminant|det', 'déterminant', ['v-det-matrice'], [])]
FOND = ['v-formes-alternees']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
