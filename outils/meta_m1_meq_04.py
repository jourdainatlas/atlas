"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 4 (Réduction des endomorphismes)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 3, 'K[X]-module associé', ['md-endomorphismes'], ['polynome-annulateur']), (4, 5, 'endomorphismes cycliques', ['md-frobenius'], ['matrice-compagnon']), (6, 9, 'invariants de similitude', ['md-similitude', 'md-frobenius'], ['facteurs-invariants']), (10, 11, 'réduction de Jordan', ['rd-jordan', 'rd-jordan-nilpotent'], ['bloc-jordan'])]
R = [('Cayley', 'Cayley-Hamilton', ['rd-cayley-hamilton'], ['polynome-caracteristique']), ('compagnon', 'matrice compagnon', ['md-frobenius'], ['matrice-compagnon']), ('nilpotent', 'nilpotents', ['rd-jordan-nilpotent'], []), ('semblables', 'similitude', ['md-similitude'], [])]
FOND = ['md-similitude']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
