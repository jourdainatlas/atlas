"""Métadonnées proposées pour la feuille Master 1, UE Mathématiques avancées, chapitre 5 (Borne supérieure et non-dénombrabilité de R)."""
from meta_ma_commun import fabriquer

PARTIES = [(1, 5, 'borne supérieure', ['od-sup-propriete'], ['borne-superieure', 'propriete-borne-superieure']), (6, 8, 'suites monotones et segments emboîtés', ['su-monotone', 'su-segments'], []), (9, 10, 'non-dénombrabilité de R', ['r-cantor'], ['denombrable'])]
R = [('borne inférieure', 'borne inférieure', [], ['borne-inferieure'])]
FOND = ['od-sup-propriete']
EXTRA = {}
meta = fabriquer(R, PARTIES, FOND, EXTRA)
