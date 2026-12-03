"""Métadonnées proposées pour la feuille Master 1, UE Analyse, dualité et convergence, chapitre 6 (L'espace C(K))."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 10, 'Stone-Weierstrass', ['fc-stone-weierstrass', 'fc-weierstrass'], ['partie-dense', 'separe-points']), (11, 16, 'Arzelà-Ascoli', ['fc-equicontinuite', 'fc-ascoli'], ['equicontinue', 'partie-relativement-compacte'])]
R = [('Bernstein', 'polynômes de Bernstein', ['fc-bernstein'], ['polynomes-bernstein']), ('lipschitz', 'fonctions lipschitziennes', ['fc-stone-weierstrass'], []), ('Hölder', 'espaces de Hölder', ['fc-ascoli'], []), ('Banach-Steinhaus', 'Banach-Steinhaus', ['f-banach-steinhaus'], []), ('Kolmogorov', 'Riesz-Fréchet-Kolmogorov', ['fc-ascoli', 'lp-densite'], ['espace-Lp', 'noyau-regularisant'])]
FOND = ['fc-stone-weierstrass']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
