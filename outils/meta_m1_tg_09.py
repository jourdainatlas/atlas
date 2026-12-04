"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 9 (Résolubilité par radicaux)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, "racines de l'unité", ['gc-cyclotomiques', 'gc-galois-cyclotomique'], ['racine-nieme-unite', 'racine-primitive']), (4, 6, 'extensions radicales', ['h90-kummer', 'gs-radicaux'], ['extension-radicale', 'extension-cyclique']), (7, 9, 'équations de degré 4 et 5', ['gs-radicaux', 'gs-engendrer-sp', 'gs-abel-ruffini'], ['polynome-resoluble-radicaux', 'groupe-resoluble'])]
R = [('Eisenstein', "critère d'Eisenstein", ['pol-eisenstein'], []), ('Sylow', 'théorèmes de Sylow', ['gf-sylow'], ['sous-groupe-sylow']), ('résoluble', 'groupes résolubles', ['gs-resolubles'], ['groupe-resoluble'])]
FOND = ['gs-radicaux']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
