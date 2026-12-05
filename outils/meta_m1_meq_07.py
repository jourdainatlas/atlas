"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 7 (Formes bilinéaires et formes quadratiques)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'formes bilinéaires', ['fq-formes'], ['forme-bilineaire', 'matrice-forme-bilineaire']), (4, 5, 'isotropie', ['fq-orthogonalite'], ['forme-quadratique', 'vecteur-isotrope']), (6, 8, 'bases orthogonales', ['fq-bases-orthogonales'], ['base-orthogonale']), (9, 9, 'réduction de Gauss', ['fq-bases-orthogonales'], ['forme-quadratique'])]
R = [('symétrique', 'formes symétriques', ['fq-formes'], ['forme-bilineaire-symetrique']), ('rang', 'rang', ['fq-formes'], ['rang-forme-bilineaire']), ('noyau', 'noyau', ['fq-orthogonalite'], ['noyau-forme-bilineaire'])]
FOND = ['fq-formes']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
