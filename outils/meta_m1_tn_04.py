"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 4 (Trace, norme et discriminant)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 1, 'discriminant', ['pol-discriminant'], ['discriminant']), (2, 7, "bases d'entiers", ['an-quadratiques', 'md-structure', 'pol-discriminant'], ['anneau-entiers']), (8, 10, 'corps composés', ['an-entiers', 'h90-norme-trace'], [])]
R = [('cyclotomique|zeta', 'corps cyclotomiques', ['gc-cyclotomiques'], ['racine-nieme-unite']), ('trace', 'trace', ['h90-norme-trace'], ['trace-extension'])]
FOND = ['an-entiers']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
