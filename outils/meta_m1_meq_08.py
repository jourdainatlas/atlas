"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 8 (Groupe orthogonal, théorèmes de Cartan-Dieudonné et de Witt)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'groupe orthogonal', ['eu-isometries', 'fq-orthogonalite'], ['groupe-orthogonal']), (3, 3, 'réflexions', ['eu-reflexions'], ['reflexion']), (4, 4, 'théorème de Cartan-Dieudonné', ['eu-reflexions'], ['reflexion', 'groupe-orthogonal']), (5, 6, 'théorèmes de Witt', ['fq-orthogonalite'], ['vecteur-isotrope'])]
R = [('SO', 'groupe spécial orthogonal', ['eu-isometries'], ['groupe-special-orthogonal']), ('isotrope', 'isotropie', ['fq-orthogonalite'], ['vecteur-isotrope'])]
FOND = ['eu-isometries']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
