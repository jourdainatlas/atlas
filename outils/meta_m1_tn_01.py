"""Métadonnées proposées pour la feuille Master 1, UE Théorie des nombres, chapitre 1 (Anneaux factoriels, principaux et euclidiens)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 4, 'idéaux', ['a-ideal', 'a-anneau-quotient'], []), (5, 10, 'anneaux noethériens', ['ac-noetheriens', 'ac-hilbert'], ['anneau-noetherien']), (11, 18, 'anneaux principaux et euclidiens', ['ac-principaux', 'an-gauss'], ['anneau-principal', 'anneau-euclidien']), (19, 22, 'anneaux factoriels', ['ac-factoriels', 'ac-divisibilite'], ['anneau-factoriel', 'element-irreductible', 'element-premier']), (23, 31, 'irréductibilité', ['ac-gauss', 'ac-contenu', 'pol-eisenstein'], ['polynome-irreductible'])]
R = [('Eisenstein', "critère d'Eisenstein", ['pol-eisenstein'], []), ('cyclotomique', 'polynômes cyclotomiques', ['gc-irreductibilite'], ['polynome-cyclotomique']), ('Gauss', 'entiers de Gauss', ['an-gauss'], [])]
FOND = ['ac-factoriels']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
