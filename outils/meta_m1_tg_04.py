"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 4 (Groupes symétriques et groupes alternés)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 9, 'décomposition en cycles', ['v-permutations'], ['groupe-symetrique']), (10, 18, 'engendrement', ['v-permutations', 'gf-actions'], ['groupe-symetrique']), (19, 22, 'simplicité des groupes alternés', ['jh-a5-simple', 'gf-non-simples'], ['groupe-alterne', 'groupe-simple']), (23, 24, 'sous-groupes distingués de Sn', ['v-permutations', 'a-distingue'], ['groupe-alterne']), (25, 25, 'groupes à 2-Sylow cyclique', ['gf-sylow', 'v-permutations'], ['signature-permutation'])]
R = [('diédral|Dn\\{', 'groupes diédraux', ['gf-diedraux'], ['groupe-diedral']), ('transposition', 'transpositions', ['v-permutations'], ['transposition']), ('conjug', 'conjugaison', ['gf-actions'], ['classe-conjugaison']), ('Sylow', 'théorèmes de Sylow', ['gf-sylow'], ['sous-groupe-sylow']), ('impair|signature|varepsilon', 'signature', ['v-permutations'], ['signature-permutation'])]
FOND = ['v-permutations']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
