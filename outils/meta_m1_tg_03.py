"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 3 (Groupes finis et théorèmes de Sylow)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 1, 'normalisateur et centralisateur', ['gf-actions'], ['normalisateur', 'centralisateur']), (2, 3, 'théorèmes de Sylow', ['gf-sylow'], ['sous-groupe-sylow']), (4, 12, 'applications des théorèmes de Sylow', ['gf-sylow', 'gf-non-simples'], ['sous-groupe-sylow']), (13, 14, 'sous-groupes de Sylow', ['gf-sylow'], ['sous-groupe-sylow'])]
R = [('ordre \\$12\\$', "groupes d'ordre 12", ['gf-ordre-12'], []), ('semi-direct|rtimes', 'produits semi-directs', ['gf-produits'], ['produit-semi-direct']), ('simple', 'groupes simples', ['gf-non-simples'], ['groupe-simple']), ('cyclique', 'groupes cycliques', ['gf-cycliques'], [])]
FOND = ['gf-sylow']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
