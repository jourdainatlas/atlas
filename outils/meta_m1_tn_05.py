"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 5 (Anneaux de Dedekind et factorisation des idéaux)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'anneaux de Dedekind', ['an-dedekind-lemmes', 'ac-locaux'], []), (4, 4, 'factorisation des idéaux', ['an-factorisation'], []), (5, 8, 'groupe des classes', ['an-inverse', 'an-classes'], ['groupe-classes']), (9, 16, 'décomposition des premiers', ['an-factorisation', 'an-quadratiques'], []), (17, 18, 'ramification', ['an-factorisation', 'pol-discriminant'], ['discriminant'])]
R = [('chinois', 'théorème chinois', ['ac-chinois'], [])]
FOND = ['an-factorisation']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
