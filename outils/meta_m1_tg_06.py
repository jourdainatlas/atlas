"""Métadonnées proposées pour la feuille Master 1, UE Théorie des groupes, chapitre 6 (Extensions de corps)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 6, "degré d'une extension", ['gs-extensions', 'gs-algebriques'], ['extension-corps', 'degre-extension']), (7, 11, 'irréductibilité', ['gs-algebriques', 'pol-eisenstein'], ['polynome-minimal']), (12, 17, 'éléments algébriques', ['gs-algebriques'], ['element-algebrique', 'extension-algebrique']), (18, 20, 'extensions quadratiques', ['gs-extensions'], ['extension-corps', 'degre-extension'])]
R = [('résultant|Res', 'résultant', ['ac-resultant'], []), ('Eisenstein', "critère d'Eisenstein", ['pol-eisenstein'], []), ('primitif|monogène', 'élément primitif', ['gc-element-primitif'], []), ('caractéristique', 'caractéristique', ['gs-extensions'], ['caracteristique-corps']), ('clôture', 'clôture algébrique', ['gs-algebriques', 'o-zorn'], ['corps-algebriquement-clos'])]
FOND = ['gs-extensions']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
