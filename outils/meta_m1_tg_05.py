"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 5 (Groupes résolubles et groupes nilpotents)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 6, 'groupe dérivé', ['hu-derive'], ['commutateur', 'groupe-derive']), (7, 10, 'groupes résolubles', ['gs-resolubles', 'jh-resolubles'], ['groupe-resoluble']), (11, 12, 'groupes nilpotents', ['gs-resolubles', 'gf-sylow'], ['groupe-resoluble']), (13, 14, 'groupes résolubles', ['gs-resolubles', 'gf-sylow'], ['groupe-resoluble'])]
R = [('Zorn', 'lemme de Zorn', ['o-zorn'], []), ('Sylow|n_\\{p\\}', 'théorèmes de Sylow', ['gf-sylow'], ['sous-groupe-sylow']), ('simple', 'groupes simples', ['gf-non-simples', 'gf-moins-de-60'], ['groupe-simple'])]
FOND = ['gs-resolubles']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
