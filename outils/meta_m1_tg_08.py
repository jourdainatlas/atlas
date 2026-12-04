"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 8 (Correspondance de Galois)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'corps fixe', ['gs-artin', 'gs-galoisiennes'], ['corps-fixe']), (4, 12, 'extensions galoisiennes', ['gs-galoisiennes', 'gs-correspondance'], ['extension-galoisienne', 'groupe-galois']), (13, 19, 'calcul de groupes de Galois', ['gs-galoisiennes', 'gs-correspondance'], ['groupe-galois']), (20, 23, 'corps finis', ['gs-corps-finis'], ['corps-fini'])]
R = [('symétrique|sigma_\\{1\\}', 'polynômes symétriques', ['pol-symetriques'], []), ('quaternions|Hq', 'groupe des quaternions', ['gf-diedraux'], []), ('diédral', 'groupes diédraux', ['gf-diedraux'], ['groupe-diedral']), ('PSL|GL', 'groupes linéaires finis', ['gs-corps-finis', 'gf-actions'], []), ('Delta', 'discriminant', ['gs-galoisiennes'], ['discriminant'])]
FOND = ['gs-galoisiennes']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
