"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 2 (Homomorphismes et actions de groupe)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 8, 'homomorphismes', ['a-morphisme'], ['morphisme-groupes']), (9, 13, 'groupes quotients', ['a-quotient', 'a-isomorphisme', 'jh-isomorphismes'], ['groupe-quotient', 'sous-groupe-distingue']), (14, 16, 'automorphismes', ['a-isomorphisme'], ['groupe-automorphismes']), (17, 33, 'actions de groupe', ['gf-actions'], ['action-groupe', 'orbite', 'stabilisateur']), (34, 38, 'produits semi-directs', ['gf-produits'], ['produit-direct-groupes', 'produit-semi-direct'])]
R = [('Burnside|colliers', 'formule de Burnside', ['gf-actions'], []), ('quaternions|Hq|ordre \\$8\\$', "groupes d'ordre 8", ['gf-ordre-8', 'gf-diedraux'], []), ('p\\^\\{3\\}|p\\^\\{r\\}|\\$p\\$-groupe', 'p-groupes', ['gf-actions'], ['p-groupe']), ('centre', 'centre', ['gf-actions'], ['centre-groupe']), ('conjugaison', 'conjugaison', ['gf-actions'], ['classe-conjugaison'])]
FOND = ['a-morphisme']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
