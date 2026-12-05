"""Métadonnées proposées pour la feuille Master 1, UE Modules et espaces quadratiques, chapitre 9 (Classification des formes quadratiques)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 1, 'formes équivalentes', ['fq-formes'], ['formes-quadratiques-equivalentes']), (2, 6, 'signature', ['fq-sylvester', 'fq-signature'], ['signature-forme-quadratique']), (7, 10, 'formes quadratiques sur un corps fini', ['gs-corps-finis', 'fq-bases-orthogonales'], ['corps-fini'])]
R = [('positive', 'formes positives', ['fq-signature'], ['forme-positive']), ('Sylvester', "loi d'inertie", ['fq-sylvester'], []), ('F\\}_\\{q|mathbb\\{F\\}', 'corps finis', ['gs-corps-finis'], ['corps-fini'])]
FOND = ['fq-sylvester']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
