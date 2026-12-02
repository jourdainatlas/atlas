"""Métadonnées proposées pour la feuille Master 1, UE Analyse complexe, chapitre 5 (Laurent et résidus)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 2, 'formule de Cauchy sur un étoilé', ['cx-cauchy-convexe', 'rs-indice'], []), (3, 10, 'séries de Laurent', ['rs-laurent', 'rs-singularites'], ['serie-laurent', 'couronne', 'singularite-isolee']), (11, 16, 'théorème des résidus', ['rs-residu', 'rs-theoreme'], ['residu', 'pole']), (17, 27, "calcul d'intégrales réelles", ['anc-residus'], ['residu'])]
R = [('méromorphe', 'fonctions méromorphes', ['rs-poles'], ['meromorphe']), ('pôle', 'pôles', ['rs-poles'], ['pole']), ('\\\\int_\\{0\\}\\^\\{2\\\\pi\\}', 'intégrales trigonométriques', ['rs-trigo'], []), ('demi-cercle', 'demi-cercle', ['rs-demi-cercle'], [])]
FOND = ['rs-residu']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
