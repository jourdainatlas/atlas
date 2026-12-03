"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 1 (Espaces métriques et normés)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'distances', ['me-espace', 'me-cauchy'], ['espace-metrique', 'suite-cauchy']), (4, 10, 'ouverts et fermés', ['me-topologie'], ['ouvert', 'ferme', 'adherence', 'interieur', 'boule-ouverte']), (11, 12, 'continuité', ['me-topologie'], ['continuite']), (13, 26, 'opérateurs bornés', ['f-operateurs'], ['norme-operateur']), (27, 36, 'normes', ['gd-normes', 'f-evn'], ['norme', 'espace-norme']), (37, 37, 'adhérence et densité', ['me-topologie'], ['adherence', 'partie-dense'])]
R = [('Hölder|Minkowski', 'inégalité de Hölder', ['lp-holder', 'lp-minkowski'], ['inegalite-holder']), ('jauge', 'jauge', ['f-evn'], ['partie-convexe']), ('Schur', 'tests de Schur', ['f-operateurs'], ['norme-operateur']), ('Hardy', 'inégalité de Hardy', ['lp-holder'], ['espace-Lp']), ('L\\^\\{p\\}|L\\^\\{q\\}', 'espaces Lp', ['lp-espaces'], ['espace-Lp']), ('équivalente', 'normes équivalentes', ['gd-equivalence'], ['normes-equivalentes'])]
FOND = ['f-evn']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
